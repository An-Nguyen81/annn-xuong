"""Do tinh nhac (khong do chu): giong co giai dieu khong, nhac nen co day khong. Dung: do_nhac.py ra.json <thu muc stem ...>"""
import json, os, sys
import numpy as np

SR, HOP = 22050, 512
NGHI_DB = -30
IM_DB = -25


def khung_db(y):
    import librosa
    return 20 * np.log10(librosa.feature.rms(y=y, frame_length=2048, hop_length=HOP)[0] + 1e-7)


def tach_not(midi):
    """Gom khung lien tiep cung ban cung thanh not: [(cao do, so khung)]."""
    ra, i = [], 0
    while i < len(midi):
        if np.isnan(midi[i]): i += 1; continue
        j = i + 1
        while j < len(midi) and not np.isnan(midi[j]) and abs(midi[j] - np.median(midi[i:j])) < .6: j += 1
        if j - i >= 4: ra.append((float(np.median(midi[i:j])), j - i))
        i = j
    return ra


def do(giong, nen):
    import librosa
    v, n = khung_db(giong), khung_db(nen); k = min(len(v), len(n)); v, n = v[:k], n[:k]
    hat = v > v.max() + NGHI_DB
    f0, co, pr = librosa.pyin(giong, fmin=130, fmax=1100, sr=SR, frame_length=2048, hop_length=HOP)
    midi = np.where(co & (pr > .3), librosa.hz_to_midi(f0), np.nan); ds = tach_not(midi); giay = HOP / SR
    c = np.array([x for x, _ in ds]); dai = np.array([d for _, d in ds]) * giay
    buoc = np.abs(np.diff(np.round(c))) if len(c) > 1 else np.array([0.])
    o = int(8 / giay); nang = [np.mean(n[i:i + o]) for i in range(0, k - o, o)]
    on = librosa.onset.onset_detect(y=nen, sr=SR, hop_length=HOP)
    return {"nen_so_giong_db": round(float(np.median(n[hat] - v[hat])), 1),
            "nen_im_luc_hat": round(float(np.mean(n[hat] < v.max() + IM_DB)), 3),
            "tam_giong_ban_cung": round(float(np.percentile(c, 95) - np.percentile(c, 5)), 1) if len(c) else 0,
            "so_not_moi_phut": round(len(c) / (k * giay) * 60, 1),
            "not_ngan_tren_0_4s": round(float(np.mean(dai >= .4)), 3) if len(c) else 0,
            "lap_nguyen_not": round(float(np.mean(buoc == 0)), 3),
            "chenh_doan_db": round(float(np.std(nang)), 1), "go_moi_giay": round(len(on) / (k * giay), 2)}


def main():
    import librosa
    kq = []
    for d in sys.argv[2:]:
        g, n = (librosa.load(os.path.join(d, x), sr=SR, mono=True)[0] for x in ("vocals.wav", "no_vocals.wav"))
        kq.append({"file": os.path.basename(d.rstrip("/\\")), **do(g, n)}); print("NHAC", kq[-1], flush=True)
    json.dump(kq, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
