"""Xử lý giọng theo nhân vật: voice/<id>.wav (edge-tts, 24k) -> voices/<id>.wav (48k) + voices/dur.json + voices/lips.json
lips: độ mở miệng o và độ "sáng" b mỗi 1/24 s (RMS + trọng tâm phổ) để nhép miệng.
Hai Mập: bão hoà nhẹ + bump 180 Hz (giọng khàn trầm); Ba Gầy: tăng presence; Bà 4: hơi khàn; Dẫn truyện: sạch.
Chạy: python voice.py"""
import json, os, numpy as np, soundfile as sf, soxr
from scipy.signal import lfilter
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
L = json.load(open(os.path.join(HERE, 'lines_vi.json'), encoding='utf-8'))
os.makedirs(os.path.join(HERE, 'voices'), exist_ok=True)

def peq(x, f, gain_db, q=1.0):
    A = 10 ** (gain_db / 40); w = 2 * np.pi * f / SR; al = np.sin(w) / (2 * q)
    b = [1 + al * A, -2 * np.cos(w), 1 - al * A]; a = [1 + al / A, -2 * np.cos(w), 1 - al / A]
    return lfilter(np.array(b) / a[0], np.array(a) / a[0], x)

dur, lips = {}, {}
for l in L:
    y, sr = sf.read(os.path.join(HERE, 'voice', l['id'] + '.wav'))
    if y.ndim > 1: y = y.mean(1)
    y = soxr.resample(y, sr, SR)
    y = y / (np.abs(y).max() + 1e-9) * .9
    who = l['who']
    if who == 'HM':
        sat = np.tanh(y * 2.4) / np.tanh(2.4); y = .72 * y + .28 * sat; y = peq(y, 180, 3.0, .8)
    elif who == 'BG': y = peq(y, 3200, 2.5, .9)
    elif who == 'B4': sat = np.tanh(y * 1.8) / np.tanh(1.8); y = .8 * y + .2 * sat; y = peq(y, 220, 2.0, .9)
    elif who == 'QTD': y = peq(y, 160, 2.0, .9)
    elif who == 'NU': y = peq(y, 4000, 1.5, 1.0)
    y = y / (np.abs(y).max() + 1e-9) * .9
    sf.write(os.path.join(HERE, 'voices', l['id'] + '.wav'), y.astype(np.float32), SR)
    dur[l['id']] = round(len(y) / SR, 3)
    hop, win = SR // 24, 4096; o, b = [], []
    pad = np.pad(y, (win // 2, win // 2)); rms, cen = [], []
    freqs = np.fft.rfftfreq(win, 1 / SR); wnd = np.hanning(win)
    for i in range(0, len(y), hop):
        fr = pad[i:i + win]
        if len(fr) < win: fr = np.pad(fr, (0, win - len(fr)))
        seg = fr[win // 2 - int(.025 * SR): win // 2 + int(.025 * SR)]
        rms.append(np.sqrt((seg ** 2).mean()))
        S = np.abs(np.fft.rfft(fr * wnd)); cen.append((S * freqs).sum() / (S.sum() + 1e-9))
    rms = np.array(rms); p = np.percentile(rms, 95) + 1e-9
    lips[l['id']] = {'o': [round(float(np.clip((r / p - .1) / .8, 0, 1)), 2) for r in rms], 'b': [round(float(np.clip((c - 1200) / 2600, 0, 1)), 2) for c in cen]}
    print(l['id'], dur[l['id']])
json.dump(dur, open(os.path.join(HERE, 'voices/dur.json'), 'w'), indent=0)
json.dump(lips, open(os.path.join(HERE, 'voices/lips.json'), 'w'))
