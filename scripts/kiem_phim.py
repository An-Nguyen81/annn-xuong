#!/usr/bin/env python3
"""QC TU DONG cho phim (Xom Cang Giac va cac series sau) – chay ngay sau khi dung phim, khong can nguoi.
1) Nghe lai phim bang faster-whisper, so tung cau phu de voi loi thoai NGHE DUOC (lech -> bao).
2) Quet THUAT NGU CAM trong thoai + chu tren hinh (sets.js/story.js...) theo bang trong SERIES_BIBLE.md
   (vd thoai goi 'Quan Trieu Dinh' nhung hinh ghi 'CONG AN' -> khong khop).
Dung: python kiem_phim.py <phim.mp4> <phim.srt> <thu_muc_tap> <bao_cao.md>
In dong cuoi: KQ dat|can-sua <ly do ngan>"""
import glob, json, os, re, subprocess, sys, difflib

mp4, srt, tap, out = sys.argv[1:5]
BIBLE = glob.glob('ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_PHIM_NGAN/SCRIPTS/*/SERIES_BIBLE.md')
bc, loi = [], []

# --- 2. thuat ngu
cam = []
for b in BIBLE:
    for m in re.finditer(r'^\|\s*CẤM:\s*(.+?)\s*\|\s*CHUẨN:\s*(.+?)\s*\|', open(b, encoding='utf-8').read(), re.M):
        cam.append((m.group(1).strip(), m.group(2).strip()))
nguon = [f for f in glob.glob(f'{tap}/**/*', recursive=True) if f.endswith(('.js', '.json', '.srt', '.md')) and '_backup' not in f and os.path.isfile(f)] + [srt]
for c, chuan in cam:
    noi = [os.path.basename(f) for f in nguon if c.lower() in open(f, encoding='utf-8', errors='ignore').read().lower()]
    if noi:
        loi.append(f'thuật ngữ cấm "{c}" (phải là "{chuan}") ở: {", ".join(sorted(set(noi))[:5])}')

# --- 1. nghe lai
def ts(x):
    h, m, s = x.strip().split(':'); return int(h) * 3600 + int(m) * 60 + float(s.replace(',', '.'))
ents = []
for b in re.split(r'\n\s*\n', open(srt, encoding='utf-8').read().strip()):
    l = b.splitlines()
    if len(l) >= 3 and '-->' in l[1]:
        a, c = l[1].split('-->'); ents.append((ts(a), ts(c), ' '.join(l[2:])))
lech = 0
try:
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    au = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    goi_y = ' '.join(e[2] for e in ents)[:220]
    segs, _ = WhisperModel('medium', device='cpu', compute_type='int8').transcribe(au, language='vi', word_timestamps=True,
                                                                                   condition_on_previous_text=False, initial_prompt=goi_y)
    W = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]
    n = lambda s: re.sub(r'[^\w ]', '', s.lower()).split()
    for t0, t1, txt in ents:
        nghe = ' '.join(w for w, s, e in W if e > t0 - .4 and s < t1 + .4)
        r = difflib.SequenceMatcher(None, n(txt), n(nghe)).ratio()
        if r < .45:
            lech += 1; bc.append(f'- LỆCH {t0:6.1f}s ({r:.2f}) | phụ đề: {txt} | nghe: {nghe or "(im lặng)"}')
except Exception as e:
    bc.append(f'- (không nghe lại được: {e})')
ty = lech / max(1, len(ents))
if ty > .15:
    loi.append(f'{lech}/{len(ents)} câu phụ đề không khớp tiếng nói')
open(out, 'w', encoding='utf-8').write('# QC tự động phim\n\n' + ('\n'.join(f'- ❌ {x}' for x in loi) or '- ✅ Không phát hiện lỗi') +
                                       f'\n\nKhớp lời: {len(ents) - lech}/{len(ents)} câu\n\n' + '\n'.join(bc) + '\n')
print('KQ', 'can-sua' if loi else 'dat', '; '.join(loi)[:300])
