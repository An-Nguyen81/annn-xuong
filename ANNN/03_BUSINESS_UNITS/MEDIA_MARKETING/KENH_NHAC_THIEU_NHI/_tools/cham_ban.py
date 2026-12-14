#!/usr/bin/env python3
"""CHẤM TỰ ĐỘNG các bản nhạc của 1 bài và chọn 2 bản tốt nhất để An nghe (không thay tai An).
Tiêu chí: tỉ lệ sai chữ (WER theo từng tiếng/từ) giữa lời Whisper nghe được và lời gốc trong song_<lang>.json.
Sai chữ càng thấp = hát càng rõ lời (ưu tiên số 1 theo NGHIEN_CUU_KENH_LON_2026-12.md mục 2C).
Dùng: python cham_ban.py <song_<lang>.json> <thu_muc_ban_tho> <thu_muc_ra> [so_ban_chon=2]
- Đọc <thu_muc_ban_tho>/<ten>_*.mp3, chép bản tốt nhất thành <thu_muc_ra>/<ten>_1.mp3, bản nhì <ten>_2.mp3.
- Ghi <thu_muc_ra>/cham_<lang>.json (điểm từng bản). Lỗi Whisper -> vẫn chọn theo thứ tự tạo, ghi "khong_cham".
Cần: pip install faster-whisper (CPU, model "small", int8). Biến WHISPER_MODEL để đổi model.
"""
import glob, json, os, re, shutil, sys, unicodedata

song_p, tho, ra = sys.argv[1:4]
k = int(sys.argv[4]) if len(sys.argv) > 4 else 2
s = json.load(open(song_p, encoding='utf-8'))
ten, lang = s['ten'], s.get('lang', 'vi')
os.makedirs(ra, exist_ok=True)
ban = sorted(glob.glob(os.path.join(tho, f'{ten}_*.mp3')), key=lambda f: int(re.findall(r'_(\d+)\.mp3$', f)[0]) if re.findall(r'_(\d+)\.mp3$', f) else 0)
if not ban:
    print('CHAM: không có bản nào của', ten); sys.exit(0)


def chu(x):
    x = unicodedata.normalize('NFC', x.lower())
    x = re.sub(r'\[[^\]]*\]', ' ', x)              # bỏ [verse]/[chorus]...
    x = re.sub(r"[^\w\s']", ' ', x)                # bỏ dấu câu, giữ chữ có dấu tiếng Việt
    return x.split()


def wer(ref, hyp):
    if not ref: return 1.0
    d = list(range(len(hyp) + 1))
    for i in range(1, len(ref) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(hyp) + 1):
            cur = d[j]
            d[j] = min(d[j] + 1, d[j - 1] + 1, prev + (ref[i - 1] != hyp[j - 1]))
            prev = cur
    return d[len(hyp)] / len(ref)


def am(f):
    """Giai ma bang ffmpeg -> float32 16 kHz mono; loi thi tra lai duong dan (faster-whisper tu giai ma).
    Ly do: faster-whisper + PyAV moi loi "open() got an unexpected keyword argument 'metadata_errors'" (run 49295420627)."""
    try:
        import subprocess, numpy as np
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True)
        return np.frombuffer(r.stdout, dtype=np.float32).copy()
    except Exception:
        return f


goc = chu(s['lyrics'])
kq = []
try:
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ.get('WHISPER_MODEL', 'small'), device='cpu', compute_type='int8')
    for f in ban:
        segs, _ = m.transcribe(am(f), language=lang, beam_size=1, vad_filter=False, condition_on_previous_text=False)
        nghe = ' '.join(x.text for x in segs)
        w = wer(goc, chu(nghe))
        kq.append({'file': os.path.basename(f), 'sai_chu': round(w, 3), 'nghe': nghe[:300]})
        print(f'CHAM {os.path.basename(f)}: sai chữ {w:.0%}')
    kq.sort(key=lambda x: x['sai_chu'])
    cach = f"whisper-{os.environ.get('WHISPER_MODEL', 'small')}"
except Exception as e:  # không để lỗi chấm làm mất nhạc
    print('CHAM lỗi, chọn theo thứ tự tạo:', e)
    kq = [{'file': os.path.basename(f), 'sai_chu': None} for f in ban]
    cach = 'khong_cham'

for i, x in enumerate(kq[:k]):
    dst = os.path.join(ra, f'{ten}_{i + 1}.mp3')
    shutil.copy(os.path.join(tho, x['file']), dst)
    x['chon'] = os.path.basename(dst)
    print('CHON', x['file'], '->', dst)
json.dump({'ten': ten, 'lang': lang, 'cach': cach, 'so_ban': len(ban), 'ket_qua': kq}, open(os.path.join(ra, f'cham_{lang}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
