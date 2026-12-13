"""Bản dựng giữ chân (v3): cắt lại phim từ timeline gốc 371 s.
- Mở đầu bằng HOOK gay cấn (flash-forward): bàn tay lạ → Hai Mập dụ Nu ở cổng trường → "Mẹ con tên gì?" → "chị Mẹ!" → đóng băng "Bé Nu sẽ đi theo chú này… hay không?"
- Nhạc hiệu 18 s → 8.7 s; tua thời gian 17 s → 8 s; bỏ đoạn lặng cuối cảnh Bà 4, đoạn đi về; bỏ thẻ "Ba mẹ nên dạy con" (đưa vào mô tả video); thẻ cuối 8 s → 4 s.
Chạy: python edl.py  (cần out/video_v3.mp4 + mix.wav + subs.json) → out/video_cut.mp4, out/mix_cut.wav, subtitles_vi_cut.srt
Sau đó: sh core/render/mux.sh out/video_cut.mp4 mix_cut.wav <đích> 24 0  (xem build.sh bước 6b)"""
import os, sys, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(HERE, 'out', sys.argv[1] if len(sys.argv) > 1 else 'video_v3.mp4')
WAV = os.path.join(HERE, 'mix.wav')
# (nguồn a, nguồn b, ghi chú) — giây theo timeline gốc story.js
SEGS = [
    (5.0, 6.8, 'HOOK: bàn tay đeo găng chìa vào'),
    (177.8, 191.3, 'HOOK: "Chú là bạn thân của mẹ con nè" → "Mẹ con tên gì?" → "chị Mẹ!"'),
    (12.0, 16.0, 'HOOK: đóng băng + câu hỏi của tập'),
    (21.9, 30.6, 'nhạc hiệu rút gọn (logo + tên tập)'),
    (37.0, 127.0, 'bếp → hẻm → bọn gian → Bà 4'),
    (133.0, 141.0, 'tua thời gian rút gọn'),
    (147.5, 315.5, 'tan trường → đối chất → phản ứng → rượt → giao người → ba tới'),
    (318.6, 337.2, 'thẻ 3 điều cần nhớ'),
    (352.4, 362.6, 'thẻ 113 / 111'),
    (363.0, 367.2, 'thẻ cuối + Gâu'),
]
XF = 0.10   # crossfade âm thanh ở mỗi mối cắt (đoạn âm thanh kéo dài thêm XF để không lệch hình)


def run(cmd):
    print(' '.join(cmd[:6]), '…'); subprocess.run(cmd, check=True)


def build_subs():
    """Giống SUBS trong main.js (cùng cách chia câu, cùng mốc), nhưng giữ cả các câu chỉ có trên thẻ chữ (L00, L37–L39) cho file .srt"""
    import re
    st = open(os.path.join(HERE, 'story.js'), encoding='utf-8').read()
    vo = dict((k, float(v)) for k, v in re.findall(r'(L\d+b?):\s*([\d.]+)', st.split('export const VO')[1].split('};')[0]))
    dur = json.load(open(os.path.join(HERE, 'voices', 'dur.json'), encoding='utf-8'))
    line = {l['id']: l for l in json.load(open(os.path.join(HERE, 'lines_vi.json'), encoding='utf-8'))}
    ids = sorted(vo, key=lambda k: vo[k]); DUR = float(re.search(r'DUR = ([\d.]+)', st).group(1)); out = []
    for n, i in enumerate(ids):
        if i == 'L35b': continue
        tx, d, t0 = line[i]['text'], dur.get(i, len(line[i]['text']) * .07), vo[i]
        parts = [p.strip() for p in re.findall(r'[^.!?]+[.!?…]*\s*', tx) if p.strip()] if len(tx) > 62 else [tx]
        tot = sum(len(p) for p in parts); acc = 0
        nxt = next((vo[j] for j in ids[n + 1:] if vo[j] > t0 + .01), DUR)
        for k, p in enumerate(parts):
            a = t0 + d * acc / tot; acc += len(p); b = t0 + d * acc / tot
            e = max(b + .35, a + .9 + len(p) / 17, a + 1.8) if k == len(parts) - 1 else b
            if k == len(parts) - 1: e = min(e, max(nxt - .05, b + .2))
            out.append({'t0': a, 't1': e, 'text': p})
    return out


def main():
    n = len(SEGS)
    # —— hình: mỗi đoạn là một input riêng (tua bằng -ss), tránh ffmpeg phải giữ hàng nghìn khung khi cắt ngược thời gian ——
    ins = []
    for a, b, _ in SEGS: ins += ['-ss', f'{a}', '-t', f'{b - a}', '-i', VID]
    fc = [f'[{i}:v]setpts=PTS-STARTPTS[v{i}]' for i in range(n)]
    fc.append(''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[ov]')
    run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[ov]', '-r', '24',
         '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', os.path.join(HERE, 'out', 'video_cut.mp4')])
    # —— âm thanh: crossfade ngắn ở mỗi mối ——
    fa = []
    for i, (a, b, _) in enumerate(SEGS):
        e = b + (XF if i < n - 1 else 0)
        fa.append(f'[0:a]atrim={a}:{e},asetpts=PTS-STARTPTS[a{i}]')
    cur = 'a0'
    for i in range(1, n):
        nxt = f'x{i}'; fa.append(f'[{cur}][a{i}]acrossfade=d={XF}:c1=tri:c2=tri[{nxt}]'); cur = nxt
    fa.append(f'[{cur}]afade=t=out:st={sum(b - a for a, b, _ in SEGS) - 0.6:.3f}:d=0.6[oa]')
    run(['ffmpeg', '-y', '-v', 'error', '-i', WAV, '-filter_complex', ';'.join(fa), '-map', '[oa]', '-c:a', 'pcm_s24le',
         os.path.join(HERE, 'mix_cut.wav')])
    # —— phụ đề: ánh xạ thời gian gốc → bản cắt ——
    subs = build_subs()
    out, off = [], 0.0
    for a, b, _ in SEGS:
        for s in subs:
            t0, t1 = max(s['t0'], a), min(s['t1'], b)
            if t1 - t0 > 0.3: out.append((off + t0 - a, off + t1 - a, s['text']))
        off += b - a
    out.sort()
    ts = lambda t: f'{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}'
    with open(os.path.join(HERE, 'subtitles_vi_cut.srt'), 'w', encoding='utf-8') as f:
        for k, (t0, t1, tx) in enumerate(out, 1): f.write(f'{k}\n{ts(t0)} --> {ts(t1)}\n{tx}\n\n')
    # —— bản đồ mốc (để ghi chương YouTube) ——
    off = 0.0
    for a, b, note in SEGS: print(f'{int(off // 60)}:{off % 60:04.1f}  {note}'); off += b - a
    print('tổng', round(off, 2), 's')


if __name__ == '__main__':
    main()
