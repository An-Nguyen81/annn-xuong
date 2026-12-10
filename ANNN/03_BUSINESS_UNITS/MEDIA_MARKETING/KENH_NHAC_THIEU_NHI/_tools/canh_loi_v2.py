#!/usr/bin/env python3
"""CANH LOI v3 – phu de KHOP TUNG CHU voi giong hat, ke ca khi AI hat khong ro.
1) Giong hat tach rieng (demucs, hoac VOC=<wav> tu giong_tre.py).
2) Do lon giong tung khung 1/24s -> env_<lang>.json (nhep mieng + biet cho nao co tieng hat).
3) CAN CUONG BUC bang MMS_FA (wav2vec2 1100 ngon ngu, can theo am thanh tung ky tu – ben voi giong hat hon whisper).
   Du phong: stable-ts.
4) CAN DP (can_dp.py): ep moi dong nam trong vung CO tieng hat, do dai hop ly, khong bo sot doan hat.
   Moc MMS lam goi y -> sua cho may can bi troi.
5) QC: % thoi gian dong loi co tieng hat that, do lech MMS vs DP. In "KQ dat|can-xem".
Dung: [VOC=/tmp/voc_vi.wav] python canh_loi_v2.py <audio.mp3> <song_<lang>.json> <thu_muc_bai> <lang>
"""
import json, os, re, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from can_dp import canh_dp

audio, sj, bai, lang = sys.argv[1:5]
_t = open(sj, encoding='utf-8').read()
try:
    song = json.loads(_t)
except Exception:
    song = json.loads(re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', _t), strict=False)
lines = [x.strip() for x in song['lyrics'].splitlines() if x.strip() and not re.match(r'^\[.*\]$', x.strip())]

voc = os.environ.get('VOC')
if not (voc and os.path.exists(voc)):
    subprocess.run(['python', '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', '/tmp/sep', audio], check=True)
    voc = next(os.path.join(r, f) for r, _, fs in os.walk('/tmp/sep') for f in fs if f == 'vocals.wav')
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', voc, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
dur = len(a) / 16000

hop = 16000 // 24
rms = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
ref = np.percentile(rms[rms > 0], 95) if (rms > 0).any() else 1
env = np.clip(rms / max(ref, 1e-6), 0, 1)
env = np.convolve(env, np.ones(3) / 3, mode='same')
json.dump([round(float(x), 3) for x in env], open(f'{bai}/env_{lang}.json', 'w'))

# ---- moc theo tung chu
prior, nguon = {}, ''
try:
    import torch
    from unidecode import unidecode
    from torchaudio.pipelines import MMS_FA as B
    model, tok, al = B.get_model(), B.get_tokenizer(), B.get_aligner()
    ws, own = [], []
    for i, ln in enumerate(lines):
        for w in ln.split():
            r = re.sub(r"[^a-z']", '', unidecode(w).lower())
            if r:
                ws.append(r); own.append((i, w))
    wav = torch.from_numpy(a.copy()).unsqueeze(0)
    with torch.inference_mode():
        em, _ = model(wav)
    spans = al(em[0], tok(ws))
    k = wav.size(1) / em.size(1) / 16000
    for (i, w), sp in zip(own, spans):
        t0, t1 = sp[0].start * k, sp[-1].end * k
        p = prior.setdefault(i, [t0, t1, []]); p[1] = t1; p[2].append((w, t0, t1))
    nguon = 'MMS_FA'
except Exception as e:
    print('MMS_FA loi, dung stable-ts:', repr(e)[:300])
    import stable_whisper
    m = stable_whisper.load_model(os.environ.get('MODEL_CANH', 'medium'), device='cpu')
    res = m.align(voc, '\n'.join(lines), language=lang, original_split=True)
    W = [(w.word.strip(), float(w.start), float(w.end)) for s in res.segments for w in s.words if w.word.strip()]
    kk = 0
    for i, ln in enumerate(lines):
        n = len(ln.split()); x = W[kk:kk + n]; kk += n
        if x:
            prior[i] = [x[0][1], x[-1][2], x]
    nguon = 'stable-ts'
prior = {i: tuple(v) for i, v in prior.items()}

out = canh_dp(lines, env, lang, prior, w_pri=.6 if nguon == 'MMS_FA' else .12)
lech = [abs(l['t0'] - prior[l['i']][0]) for l in out if l['i'] in prior]
e24 = np.asarray(env)
phu = [float(np.mean(e24[int(l['t0'] * 24):max(int(l['t1'] * 24), int(l['t0'] * 24) + 1)] > .12)) for l in out]
json.dump({'dur': round(dur, 2), 'lang': lang, 'nguon': f'{nguon}+DP tieng hat', 'total_lines': len(lines),
           'qc': {'phu_tieng_hat_tb': round(float(np.mean(phu)), 2), 'lech_tb_s': round(float(np.mean(lech)) if lech else 0, 2),
                  'dong_lech_hon_2s': int(sum(x > 2 for x in lech))},
           'lines': out}, open(f'{bai}/canh_{lang}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def ts(x):
    ms = int(round(x * 1000)); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
with open(f'{bai}/phu-de-{lang}.srt', 'w', encoding='utf-8') as f:
    for i, l in enumerate(out, 1):
        f.write(f"{i}\n{ts(l['t0'])} --> {ts(l['t1'] + .3)}\n{l['text']}\n\n")
for l in out:
    p = prior.get(l['i'], (None,))[0]
    print(f"  {l['t0']:6.2f}-{l['t1']:6.2f}  {nguon}:{p if p is None else round(p, 2)}  {l['text']}")
ok = np.mean(phu) >= .7 and sum(x > 2 for x in lech) <= max(2, len(lines) // 8)
print(f"KQ {'dat' if ok else 'can-xem'} canh {lang}: {len(out)}/{len(lines)} dong, phu tieng hat {np.mean(phu):.0%}, lech {nguon}-DP tb {np.mean(lech) if lech else 0:.2f}s")
