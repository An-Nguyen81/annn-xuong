#!/usr/bin/env python3
"""DO KHACH QUAN nhieu ban nhac thieu nhi de so sanh phuong an giong (khong thay tai An).
Moi file do:
  - do_dai_s, lufs (ffmpeg ebur128), bpm_do (librosa beat_track tren ban tron)
  - tach giong demucs htdemucs -> f0 (pyin: trung vi/p10/p90), do_sang_hz (spectral centroid giong hat, khung co tieng),
    formant_x_so_ref (he so co gian bao pho so voi giong cua file --ref, vd ban v1 TT-20261214_VI_1 "giong nguoi lon"; >1 = thanh quan ngan hon),
    rung_giong (vibrato: ti le nang luong dao dong F0 4-8 Hz trong cac doan hat lien tuc; thap = thang giong), giong_vao_s (giay giong hat dau tien)
  - Whisper (faster-whisper, CPU int8): sai_chu_<model> = WER theo tieng so voi loi goc (cung cach tinh cham_ban.py),
    hook_s = giay xuat hien "nu na" dau tien (word timestamps)
Dung: python do_giong.py <song_vi.json> <ra.json> <a.mp3> [b.mp3 ...] [--ref ref.mp3] [--whisper small[,medium]] [--tam /tmp/dg]
Can: pip install demucs librosa praat-parselmouth soundfile faster-whisper "setuptools<81"; ffmpeg.
"""
import argparse, json, os, re, subprocess, sys, unicodedata
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def chu(x):
    x = unicodedata.normalize('NFC', x.lower())
    x = re.sub(r'\[[^\]]*\]', ' ', x)
    x = re.sub(r"[^\w\s']", ' ', x)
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


def doc_16k(p):
    """Giai ma bang ffmpeg -> float32 16 kHz mono (tranh loi PyAV 'metadata_errors' cua faster-whisper)."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def lufs(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True)
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)
    return float(m[-1]) if m else None


def bpm(p):
    import librosa
    y, sr = librosa.load(p, sr=22050, mono=True)
    t, _ = librosa.beat.beat_track(y=y, sr=sr)
    t = float(np.atleast_1d(t)[0])
    return round(t, 1), round(len(y) / sr, 1)


def tach(p, tam):
    ten = os.path.splitext(os.path.basename(p))[0]
    d = os.path.join(tam, 'htdemucs', ten)
    if not os.path.isfile(os.path.join(d, 'vocals.wav')):
        subprocess.run([sys.executable, '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', tam, p], check=True)
    return os.path.join(d, 'vocals.wav')


def do_vocal(voc):
    import librosa
    y, sr = librosa.load(voc, sr=16000, mono=True)
    hop = 320
    f0, v, pr = librosa.pyin(y, fmin=80, fmax=1000, sr=sr, frame_length=1024, hop_length=hop)
    tot = v & (pr > .5) & np.isfinite(f0)
    f = f0[tot]
    kq = {}
    if len(f):
        kq['f0_trung_vi'] = round(float(np.median(f)), 1)
        kq['f0_p10'] = round(float(np.percentile(f, 10)), 1)
        kq['f0_p90'] = round(float(np.percentile(f, 90)), 1)
    # vibrato: doan hat lien tuc >= 0.6 s, F0 (cent) bo xu huong cham, nang luong 4-8 Hz / tong nang luong dao dong 1-12 Hz
    fr = sr / hop; tl = []
    i = 0
    while i < len(tot):
        if tot[i]:
            j = i
            while j < len(tot) and tot[j]: j += 1
            if j - i >= int(0.6 * fr):
                c = 1200 * np.log2(f0[i:j] / np.median(f0[i:j]))
                c = c - np.convolve(c, np.ones(9) / 9, mode='same')
                P = np.abs(np.fft.rfft(c * np.hanning(len(c)))) ** 2; fq = np.fft.rfftfreq(len(c), 1 / fr)
                tong = P[(fq >= 1) & (fq <= 12)].sum()
                if tong > 0: tl.append((P[(fq >= 4) & (fq <= 8)].sum() / tong, j - i))
            i = j
        else:
            i += 1
    if tl: kq['rung_giong'] = round(float(np.average([x for x, _ in tl], weights=[w for _, w in tl])), 3)
    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop))
    e = S.sum(0); m = e >= np.percentile(e, 60)
    cen = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
    kq['do_sang_hz'] = round(float(np.median(cen[m])), 0)
    rms = librosa.feature.rms(S=S, frame_length=1024)[0]; db = 20 * np.log10(rms / (rms.max() + 1e-9) + 1e-9)
    on = np.where(db > -25)[0]
    kq['giong_vao_s'] = round(float(on[0] * hop / sr), 1) if len(on) else None
    return kq


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('song'); ap.add_argument('ra'); ap.add_argument('files', nargs='+')
    ap.add_argument('--ref', default=''); ap.add_argument('--whisper', default=os.environ.get('WHISPER_MODEL', 'small'))
    ap.add_argument('--tam', default='/tmp/do_giong')
    a = ap.parse_args()
    s = json.load(open(a.song, encoding='utf-8'))
    goc = chu(s['lyrics'])
    os.makedirs(a.tam, exist_ok=True)
    from giong_tre_v2 import do_gian_formant
    ref_voc = tach(a.ref, a.tam) if a.ref and os.path.isfile(a.ref) else ''
    kq = []
    for p in a.files:
        x = {'file': os.path.basename(p)}
        try:
            x['bpm_do'], x['do_dai_s'] = bpm(p); x['lufs'] = lufs(p)
            voc = tach(p, a.tam); x.update(do_vocal(voc))
            if ref_voc:
                fm = do_gian_formant(ref_voc, voc); x['formant_x_so_ref'] = fm['he_so_formant_do_duoc']; x['formant_tuong_quan'] = fm['tuong_quan']
        except Exception as e:
            x['loi_do'] = str(e)[:200]
        print('DO', json.dumps(x, ensure_ascii=False), flush=True)
        kq.append(x)
    try:
        from faster_whisper import WhisperModel
        for mn in [m for m in a.whisper.split(',') if m]:
            wm = WhisperModel(mn, device='cpu', compute_type='int8')
            for x, p in zip(kq, a.files):
                segs, _ = wm.transcribe(doc_16k(p), language=s.get('lang', 'vi'), beam_size=1, vad_filter=False,
                                        condition_on_previous_text=False, word_timestamps=True)
                segs = list(segs); nghe = ' '.join(g.text for g in segs)
                x[f'sai_chu_{mn}'] = round(wer(goc, chu(nghe)), 3)
                if mn == a.whisper.split(',')[0]:
                    x['nghe'] = nghe[:400]
                    w = [(chu(t.word), t.start) for g in segs for t in (g.words or [])]
                    w = [(c[0], st) for c, st in w if c]
                    hk = next((w[k][1] for k in range(len(w) - 1) if w[k][0] == 'nu' and w[k + 1][0] in ('na', 'nà', 'nả', 'ná', 'nạ', 'nã')), None)
                    x['hook_s'] = round(hk, 1) if hk is not None else None
                print('WHISPER', mn, x['file'], x[f'sai_chu_{mn}'], x.get('hook_s'), flush=True)
    except Exception as e:
        print('Whisper loi:', e, flush=True)
    json.dump(kq, open(a.ra, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
