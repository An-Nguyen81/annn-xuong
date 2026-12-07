"""Giọng tiếng Việt bằng VieNeu-TTS v3 Turbo (CPU, ONNX, Apache-2.0) – thay thế tương thích cho
Lemo core/tts/tts_zh.py (edge-tts). Cùng đầu vào/đầu ra: lines.json -> out_dir/<id>.wav + out_dir/dur.json.

Dùng:  python tts_vieneu.py lines_vi.json voice/ [--cast cast_vieneu.json] [--list]
- Giọng từng câu: trường "vieneu_voice" của câu  >  cast_vieneu.json (theo "who")  >  CAST mặc định bên dưới.
- "rate"/"pitch" kiểu edge-tts (+8%, +45Hz) được quy đổi và áp bằng ffmpeg để giữ tính cách nhân vật
  (ví dụ bé Nu giọng cao hơn).
- Đọc "say" nếu có (cách đọc khác chữ hiển thị), không thì "text".
- Phim Lemo đặt mốc thoại cố định (story.js), nên nếu out_dir/dur.json cũ (bản edge-tts) có sẵn thì câu nào
  dài hơn bản cũ >5% sẽ được đọc nhanh lên (tối đa 1.3x) để không đè sang câu kế tiếp.
- Lỗi bất kỳ câu nào -> thoát mã 1 để build.sh tự quay về edge-tts cho cả tập (giữ giọng đồng nhất).
"""
import argparse, json, math, os, re, subprocess, sys, tempfile

# Nhân vật -> (giọng VieNeu, tần số gốc ước lượng để quy đổi Hz -> nửa cung)
CAST = {
    'NAR': ('Hải Đăng', 120), 'MOM': ('Ngọc Huyền', 210), 'NU': ('Quỳnh Anh', 220),
    'DAD': ('Thiện Minh', 120), 'HM': ('Quốc Tuấn', 110), 'BG': ('Minh Triết', 125),
    'B4': ('Kim Thanh', 200), 'TEA': ('Mai Anh', 210), 'GUA': ('Đức Trí', 115),
    'PAR': ('Thái Sơn', 120), 'QTD': ('Minh Đức', 115),
}
MALE_BASE, FEMALE_BASE = 120, 210


def num(s, unit):
    m = re.match(r'^\s*([+-]?\d+(?:\.\d+)?)\s*' + unit + r'\s*$', str(s or '0' + unit))
    return float(m.group(1)) if m else 0.0


def resolve(vieneu, want):
    """Tìm voice_id theo nhãn (không phân biệt hoa thường/dấu cách)."""
    norm = lambda x: re.sub(r'\s+', ' ', str(x)).strip().lower()
    for label, vid in vieneu.list_preset_voices():
        if norm(want) in (norm(label), norm(vid)) or norm(label).startswith(norm(want)):
            return vid
    return None


def fx(src, dst, rate_pct, pitch_hz, base):
    """pitch (Hz kiểu edge) -> hệ số k; rate -> atempo. Ra 48 kHz mono."""
    k = (base + pitch_hz) / base if pitch_hz else 1.0
    tempo = (1 + rate_pct / 100.0) / k
    chain = []
    if abs(k - 1) > 1e-3:
        chain += [f'asetrate=48000*{k:.5f}', 'aresample=48000']
    while tempo > 2.0: chain.append('atempo=2.0'); tempo /= 2.0
    while tempo < 0.5: chain.append('atempo=0.5'); tempo /= 0.5
    if abs(tempo - 1) > 1e-3: chain.append(f'atempo={tempo:.5f}')
    cmd = ['ffmpeg', '-y', '-v', 'error', '-i', src, '-ac', '1', '-ar', '48000']
    if chain: cmd += ['-af', ','.join(chain)]
    subprocess.run(cmd + [dst], check=True)


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', f], text=True).strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('lines'); ap.add_argument('out_dir')
    ap.add_argument('--cast'); ap.add_argument('--list', action='store_true')
    a = ap.parse_args()
    from vieneu import Vieneu  # pip install vieneu (CPU, không cần torch)
    v = Vieneu()
    if a.list:
        for label, vid in v.list_preset_voices(): print(f'{label}\t{vid}')
        return
    cast = dict(CAST)
    if a.cast and os.path.exists(a.cast):
        for who, val in json.load(open(a.cast, encoding='utf-8')).items():
            cast[who] = (val, cast.get(who, (val, MALE_BASE))[1]) if isinstance(val, str) else tuple(val)
    lines = json.load(open(a.lines, encoding='utf-8'))
    os.makedirs(a.out_dir, exist_ok=True)
    old_p = os.path.join(a.out_dir, 'dur.json')
    old = json.load(open(old_p, encoding='utf-8')) if os.path.exists(old_p) else {}
    ids, durs, over = {}, {}, []
    tmp = tempfile.mkdtemp()
    for l in lines:
        who = l.get('who', 'NAR')
        name, base = cast.get(who, ('Hải Đăng', MALE_BASE))
        name = l.get('vieneu_voice', name)
        if name not in ids:
            ids[name] = resolve(v, name)
            if not ids[name]: raise SystemExit(f'Không có giọng VieNeu "{name}" (chạy --list để xem)')
        raw = os.path.join(tmp, l['id'] + '.wav')
        audio = v.infer(l.get('say') or l['text'], voice=ids[name])
        v.save(audio, raw)
        out = os.path.join(a.out_dir, l['id'] + '.wav')
        fx(raw, out, num(l.get('rate'), '%'), num(l.get('pitch'), 'Hz'), base)
        d, ref = dur(out), float(old.get(l['id'], 0) or 0)
        if ref and d > ref * 1.05:
            f = min(d / ref, 1.3)
            tmpf = out + '.fast.wav'
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-af', f'atempo={f:.4f}', tmpf], check=True)
            os.replace(tmpf, out); d = dur(out)
            if d > ref * 1.05: over.append(f"{l['id']} {d:.2f}s > {ref:.2f}s")
        durs[l['id']] = round(d, 3)
        print(f"{l['id']} {who:<4} {name:<12} {d:.2f}s" + (f" (cũ {ref:.2f}s)" if ref else ''))
    json.dump(durs, open(os.path.join(a.out_dir, 'dur.json'), 'w', encoding='utf-8'), indent=0)
    print(f'VieNeu: {len(durs)} câu xong')
    if over: print('CẢNH BÁO còn dài hơn bản cũ (nghe lại chỗ nối câu):', '; '.join(over))


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        print(f'tts_vieneu lỗi: {type(e).__name__}: {e}', file=sys.stderr); sys.exit(1)
