#!/usr/bin/env python3
"""GIONG TRE EM v2 – lam giong hat AI (nghe nhu nguoi lon) tre ra, KHONG can giong mau cua ai.
Thay giong_tre.py (rubberband 2 luot -> meo). Cach lam (xem GIONG_TRE_EM.md):
 1) Demucs htdemucs (MIT) tach giong hat / nhac nen.
 2) Do F0 giong hat (librosa pyin) TRUOC; sau khi doi do lai F0 + he so co gian formant thuc te (so bao pho).
 3) Doi giong 1 LUOT, cong cu chat luong cao:
      praat (mac dinh): Praat "Change gender" (PSOLA) – nang formant x FORMANT (mac dinh 1.18, thanh quan ngan nhu tre 5-7 tuoi),
                        nang cao do K cung (tu dong: chi khi F0 trung vi < 250 Hz, toi da 3 cung; 0 = giu giai dieu).
      world: vocoder WORLD (pyworld) – co gian phong bao pho x FORMANT, F0 x 2^(K/12).
    Neu K != 0 thi nhac nen cung nang K cung (rubberband) de dung tong.
 4) Do lai; tron giong moi + nhac nen, chuan -14 LUFS, ghi <ra>.mp3 (KHONG ghi de ban goc).
 5) Ghi <ra>.json (so do) de bao cao/QC.
Dung: python giong_tre_v2.py <vao.mp3> <ra.mp3> [--cach praat|world] [--formant 1.18] [--cung auto|0..4] [--sep thu_muc_demucs]
Can: pip install demucs librosa praat-parselmouth soundfile pyworld "setuptools<81"; apt rubberband-cli ffmpeg.
Giay phep: demucs MIT, librosa ISC, parselmouth/Praat GPL-3 (chi la cong cu xu ly – am thanh dau ra la cua kenh), pyworld MIT, WORLD BSD.
"""
import argparse, json, os, shutil, subprocess, sys
import numpy as np


def sh(*a):
    print('$', ' '.join(map(str, a)), flush=True)
    subprocess.run([str(x) for x in a], check=True)


def doc_mono(p, sr=None):
    import soundfile as sf
    y, r = sf.read(p, always_2d=True)
    y = y.mean(axis=1)
    if sr and r != sr:
        import librosa
        y = librosa.resample(y, orig_sr=r, target_sr=sr); r = sr
    return y.astype(np.float64), r


def do_f0(wav):
    """F0 cac khung co tieng hat ro (pyin, 80-1000 Hz). Tra ve dict trung vi / trung binh / p10 / p90 (Hz)."""
    import librosa
    y, sr = doc_mono(wav, 16000)
    f0, v, p = librosa.pyin(y, fmin=80, fmax=1000, sr=sr, frame_length=1024, hop_length=320)
    f = f0[v & (p > .5) & np.isfinite(f0)]
    if not len(f): return {'trung_vi': 0, 'trung_binh': 0, 'p10': 0, 'p90': 0, 'so_khung': 0}
    return {'trung_vi': round(float(np.median(f)), 1), 'trung_binh': round(float(np.mean(f)), 1),
            'p10': round(float(np.percentile(f, 10)), 1), 'p90': round(float(np.percentile(f, 90)), 1), 'so_khung': int(len(f))}


def _bao_pho(wav):
    """Phong bao pho trung binh (LTAS, lam tron bang cepstrum) cua cac khung to nhat (co tieng hat)."""
    import librosa
    y, sr = doc_mono(wav, 16000)
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512)) ** 2
    e = S.sum(0); S = S[:, e >= np.percentile(e, 70)]
    L = np.log(S.mean(1) + 1e-12)
    c = np.fft.irfft(L); c[40:-40] = 0
    return np.linspace(0, sr / 2, len(L)), np.fft.rfft(c).real[:len(L)]


def do_gian_formant(truoc, sau):
    """Uoc luong he so co gian formant THUC TE giua 2 file giong: tim a sao cho bao_pho_sau(f) ~ bao_pho_truoc(f/a), 300-4500 Hz.
    (Do formant F1/F2 tung khung bang Praat KHONG tin duoc voi giong hat F0 ~300 Hz – hai hoa cach qua xa.)"""
    f, A = _bao_pho(truoc); _, B = _bao_pho(sau)
    m = (f > 300) & (f < 4500); tot = (-1.0, 1.0)
    for al in np.arange(0.8, 1.41, 0.005):
        r = float(np.corrcoef(np.interp(f[m] / al, f, A), B[m])[0, 1])
        if r > tot[0]: tot = (r, float(al))
    return {'he_so_formant_do_duoc': round(tot[1], 3), 'tuong_quan': round(tot[0], 3)}


def doi_praat(voc, ra, formant, cung, f0_tv):
    import parselmouth, soundfile as sf
    from parselmouth.praat import call
    import soundfile as sf
    y, sr = sf.read(voc, always_2d=True)
    moi = (f0_tv * 2 ** (cung / 12)) if cung else 0          # 0 = giu nguyen cao do
    kenh = []
    for c in range(y.shape[1]):
        s = parselmouth.Sound(y[:, c], sampling_frequency=sr)
        o = call(s, 'Change gender', 100, 900, formant, moi, 1.0, 1.0)
        z = o.values[0]
        z = np.pad(z, (0, max(0, len(y) - len(z))))[:len(y)]
        kenh.append(z)
    sf.write(ra, np.stack(kenh, 1), sr, subtype='PCM_16')


def doi_world(voc, ra, formant, cung):
    import pyworld as pw, soundfile as sf
    y, sr = sf.read(voc, always_2d=True)
    m = y.mean(axis=1).astype(np.float64)
    f0, t = pw.harvest(m, sr, f0_floor=80, f0_ceil=1000, frame_period=5.0)
    sp = pw.cheaptrick(m, f0, t, sr); ap = pw.d4c(m, f0, t, sr)
    n = sp.shape[1]; idx = np.arange(n); src = idx / formant
    sp2 = np.stack([np.interp(src, idx, row) for row in sp])
    ap2 = np.stack([np.interp(src, idx, row) for row in ap])
    z = pw.synthesize(f0 * 2 ** (cung / 12), sp2, ap2, sr, frame_period=5.0)
    z = np.pad(z, (0, max(0, len(m) - len(z))))[:len(m)]
    # giu nguyen do lon tuong doi
    z *= (np.sqrt(np.mean(m ** 2)) / (np.sqrt(np.mean(z ** 2)) + 1e-9))
    sf.write(ra, np.stack([z, z], 1), sr, subtype='PCM_16')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('vao'); ap.add_argument('ra')
    ap.add_argument('--cach', default=os.environ.get('GIONG_TRE_CACH', 'praat'), choices=['praat', 'world'])
    ap.add_argument('--formant', type=float, default=float(os.environ.get('GIONG_TRE_FORMANT', '1.18')))
    ap.add_argument('--cung', default=os.environ.get('GIONG_TRE_CUNG', 'auto'))
    ap.add_argument('--sep', default='', help='thu muc demucs da tach san (co vocals.wav, no_vocals.wav)')
    ap.add_argument('--tam', default='/tmp/giong_tre_v2')
    a = ap.parse_args()
    os.makedirs(a.tam, exist_ok=True)
    ten = os.path.splitext(os.path.basename(a.vao))[0]

    # 1) tach giong
    sep = a.sep
    if not (sep and os.path.isfile(os.path.join(sep, 'vocals.wav'))):
        out = os.path.join(a.tam, 'sep')
        sh(sys.executable, '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', out, a.vao)
        sep = os.path.join(out, 'htdemucs', ten)
    voc, nen = os.path.join(sep, 'vocals.wav'), os.path.join(sep, 'no_vocals.wav')

    # 2) do truoc
    f_truoc = do_f0(voc)
    print('TRUOC F0', f_truoc, flush=True)
    tv = f_truoc['trung_vi']
    if a.cung == 'auto':
        cung = int(np.clip(round(12 * np.log2(300 / tv)), 0, 3)) if 0 < tv < 250 else 0
    else:
        cung = int(a.cung)

    # 3) doi giong
    v2 = os.path.join(a.tam, f'{ten}_voc_{a.cach}_{a.formant}.wav')
    if a.cach == 'praat': doi_praat(voc, v2, a.formant, cung, tv)
    else: doi_world(voc, v2, a.formant, cung)
    n2 = nen
    if cung:
        n2 = os.path.join(a.tam, f'{ten}_nen_{cung}.wav')
        sh('rubberband', '-3', '-q', '-F', '-p', cung, nen, n2)

    # 4) do sau + tron
    f_sau = do_f0(v2); fm = do_gian_formant(voc, v2)
    print('SAU F0', f_sau, 'formant', fm, flush=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.ra)), exist_ok=True)
    sh('ffmpeg', '-v', 'error', '-y', '-i', v2, '-i', n2, '-filter_complex',
       '[0:a]aresample=44100,highpass=f=90,volume=1.1[v];[1:a]aresample=44100[n];[v][n]amix=inputs=2:normalize=0,'
       'loudnorm=I=-14:TP=-1.5:LRA=11[o]', '-map', '[o]', '-ar', '44100', '-b:a', '192k', a.ra)
    kq = {'vao': os.path.basename(a.vao), 'ra': os.path.basename(a.ra), 'cach': a.cach, 'formant_x': a.formant,
          'nang_cung': cung, 'f0_truoc_hz': f_truoc, 'f0_sau_hz': f_sau, 'formant_do_duoc': fm,
          'f0_trong_vung_tre_250_400': bool(250 <= f_sau['trung_vi'] <= 400)}
    json.dump(kq, open(os.path.splitext(a.ra)[0] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    shutil.copy(v2, os.path.splitext(a.ra)[0] + '_vocal.wav') if os.environ.get('GIU_VOCAL') == '1' else None
    print(f"GIONG TRE v2 {a.cach}: F0 trung vi {tv} -> {f_sau['trung_vi']} Hz, formant x{a.formant}, nang {cung} cung -> {a.ra}")


if __name__ == '__main__':
    main()
