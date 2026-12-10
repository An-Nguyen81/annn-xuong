#!/usr/bin/env python3
"""GIONG TRE EM – bao dam giong hat nghe nhu be 5-7 tuoi, du AI tao nhac hat giong nguoi lon.
1) Demucs tach giong hat / nhac nen.
2) Do cao do giong (F0 trung vi). Tre em ~280-400 Hz; nguoi lon nu ~180-250 Hz.
3) Doi "kich thuoc thanh quan" (formant) len ~1.3 lan ma giu nguyen giai dieu: rubberband 2 luot
   (nang cao do kem formant, roi ha cao do giu formant) -> am sac nho, trong nhu tre con.
4) Neu giong van thap: nang ca bai (giong + nhac nen) them vai cung, cung mot luc -> van dung tong.
5) Tron lai, chuan do lon, ghi de mp3 (ban goc cat vao audio/goc/). Ghi audio/giong_tre_<lang>.json de QC.
Dung: python giong_tre.py <file.mp3> <lang>   -> in "GIONG <lang> f0 truoc->sau"; de lai /tmp/voc_<lang>.wav (giong da doi, 16k) cho buoc can loi.
"""
import json, os, shutil, subprocess, sys
import numpy as np

mp3, lang = sys.argv[1], sys.argv[2]
d = os.path.dirname(mp3)
mk = os.path.join(d, f'giong_tre_{lang}.json')
SEP = f'/tmp/sep_{lang}'


def sh(*a):
    subprocess.run(a, check=True)


def f0_trung_vi(wav):
    import librosa
    y, sr = librosa.load(wav, sr=16000, mono=True)
    # chi lay cac doan co tieng hat (de pyin nhanh): toi da 60s co nang luong lon
    hop = 1600; rms = np.array([np.sqrt(np.mean(y[i:i + hop] ** 2)) for i in range(0, len(y), hop)])
    idx = np.argsort(rms)[::-1][:600]; idx.sort()
    yy = np.concatenate([y[i * hop:(i + 1) * hop] for i in idx]) if len(idx) else y
    f0, v, p = librosa.pyin(yy, fmin=110, fmax=900, sr=sr, frame_length=1024)
    f = f0[v & (p > .5)]
    return float(np.median(f)) if len(f) else 0.0


if os.path.exists(mk):
    j = json.load(open(mk)); print(f"GIONG {lang} da xu ly truoc: {j}")
    shutil.rmtree(SEP, ignore_errors=True)
    sh('python', '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', SEP, mp3)
    voc = next(os.path.join(r, f) for r, _, fs in os.walk(SEP) for f in fs if f == 'vocals.wav')
    sh('ffmpeg', '-v', 'error', '-y', '-i', voc, '-ac', '1', '-ar', '16000', f'/tmp/voc_{lang}.wav')
    sys.exit(0)

shutil.rmtree(SEP, ignore_errors=True)
sh('python', '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', SEP, mp3)
voc = next(os.path.join(r, f) for r, _, fs in os.walk(SEP) for f in fs if f == 'vocals.wav')
nen = voc.replace('vocals.wav', 'no_vocals.wav')
f_truoc = f0_trung_vi(voc)
FORMANT = 5  # cung: formant x 2^(5/12) ~ 1.33
key = int(np.clip(round(12 * np.log2(300 / f_truoc)), 0, 5)) if f_truoc > 0 else 3
sh('rubberband', '-3', '-q', '-p', str(FORMANT), voc, '/tmp/v1.wav')            # cao do + formant cung len
sh('rubberband', '-3', '-q', '-F', '-p', str(key - FORMANT), '/tmp/v1.wav', '/tmp/v2.wav')  # ha cao do ve (+key), giu formant da nang
if key:
    sh('rubberband', '-3', '-q', '-F', '-p', str(key), nen, '/tmp/n2.wav')
else:
    shutil.copy(nen, '/tmp/n2.wav')
f_sau = f0_trung_vi('/tmp/v2.wav')
os.makedirs(os.path.join(d, 'goc'), exist_ok=True)
shutil.move(mp3, os.path.join(d, 'goc', os.path.basename(mp3)))
sh('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/v2.wav', '-i', '/tmp/n2.wav', '-filter_complex',
   '[0:a]volume=1.15[v];[1:a]volume=0.95[n];[v][n]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]',
   '-map', '[o]', '-ar', '44100', '-b:a', '192k', mp3)
sh('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/v2.wav', '-ac', '1', '-ar', '16000', f'/tmp/voc_{lang}.wav')
kq = {'f0_truoc': round(f_truoc), 'f0_sau': round(f_sau), 'formant_cung': FORMANT, 'nang_tong_cung': key,
      'dat': bool(f_sau >= 260)}
json.dump(kq, open(mk, 'w'))
print(f"GIONG {lang} f0 {kq['f0_truoc']}Hz -> {kq['f0_sau']}Hz, formant +{FORMANT}, tong +{key}, {'DAT' if kq['dat'] else 'CHUA DAT'}")
