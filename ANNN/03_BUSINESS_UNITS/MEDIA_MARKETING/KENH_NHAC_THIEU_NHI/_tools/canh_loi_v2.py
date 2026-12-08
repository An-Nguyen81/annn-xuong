#!/usr/bin/env python3
"""CANH LOI v2 – phu de KHOP TUNG CHU voi giong hat (ke ca khi AI hat khong ro):
1) Demucs tach rieng giong hat (bo nhac nen).
2) stable-ts CAN CUONG BUC (forced alignment) dung loi da viet vao giong hat -> moc giay cho tung chu
   (khong can nhan dang dung chu, chi can biet luc nao co tieng hat tuong ung).
3) Tinh do lon giong hat tung khung 1/24s (env_<lang>.json) de nhan vat nhep mieng dung luc hat.
Dung: python canh_loi_v2.py <audio.mp3> <song_<lang>.json> <thu_muc_bai> <lang>
Ra: canh_<lang>.json, env_<lang>.json, phu-de-<lang>.srt
"""
import json, os, re, subprocess, sys
import numpy as np

audio, sj, bai, lang = sys.argv[1:5]
song = json.load(open(sj, encoding='utf-8'))
lines = []
for raw in song['lyrics'].splitlines():
    s = raw.strip()
    if not s or re.match(r'^\[.*\]$', s):
        continue
    lines.append(s)

# 1) tach giong
subprocess.run(['python', '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', '/tmp/sep', audio], check=True)
voc = next(os.path.join(r, f) for r, _, fs in os.walk('/tmp/sep') for f in fs if f == 'vocals.wav')
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', voc, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
dur = len(a) / 16000

# 3) do lon giong theo khung 24fps (chuan hoa 0..1)
hop = 16000 // 24
rms = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
ref = np.percentile(rms[rms > 0], 95) if (rms > 0).any() else 1
env = np.clip(rms / max(ref, 1e-6), 0, 1)
env = np.convolve(env, np.ones(3) / 3, mode='same')
json.dump([round(float(x), 3) for x in env], open(f'{bai}/env_{lang}.json', 'w'))

# 2) can cuong buc
import stable_whisper
m = stable_whisper.load_model(os.environ.get('MODEL_CANH', 'medium'), device='cpu')
res = m.align(voc, '\n'.join(lines), language=lang, original_split=True)
W = [(w.word.strip(), float(w.start), float(w.end)) for s in res.segments for w in s.words if w.word.strip()]
# gan chu ve tung dong theo thu tu
out, k = [], 0
for i, ln in enumerate(lines):
    n = len(ln.split())
    ws = W[k:k + n]; k += n
    if not ws:
        continue
    out.append({'i': i, 'text': ln, 't0': round(ws[0][1], 2), 't1': round(ws[-1][2], 2),
                'words': [{'w': x[0], 't0': round(x[1], 2), 't1': round(x[2], 2)} for x in ws]})
# chong dinh: moi dong toi thieu 0.6s, khong chong len dong sau
for a_, b_ in zip(out, out[1:]):
    a_['t1'] = min(max(a_['t1'], a_['t0'] + .6), b_['t0'])
json.dump({'dur': round(dur, 2), 'lang': lang, 'nguon': 'demucs+stable-ts align', 'matched': len(W), 'total_words': sum(len(l.split()) for l in lines),
           'lines': out}, open(f'{bai}/canh_{lang}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def ts(x):
    ms = int(round(x * 1000)); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
with open(f'{bai}/phu-de-{lang}.srt', 'w', encoding='utf-8') as f:
    for i, l in enumerate(out, 1):
        f.write(f"{i}\n{ts(l['t0'])} --> {ts(l['t1'] + .3)}\n{l['text']}\n\n")
# kiem: tieng hat thuc su co o vung moi dong khong (env trung binh)
im = [l for l in out if (lambda seg: float(np.mean(seg)) if len(seg) else 0.0)(env[int(l['t0'] * 24):int(l['t1'] * 24) + 1]) < .08]
print(f"OK canh {lang}: {len(out)}/{len(lines)} dong, {len(im)} dong roi vao cho KHONG co tieng hat")
