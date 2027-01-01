"""Phối bắt tai theo cấu hình: câu móc hát trước, đoạn bung có hát, trầm dồn vào 90-300 Hz.
python phoi.py <cau-hinh.json> <thu-muc-giong-tach> <thu-muc-ra>"""
import json, subprocess, sys, numpy as np
from pathlib import Path
from scipy.ndimage import uniform_filter1d as tb
from scipy.signal import butter, sosfilt
SR = 44100; rng = np.random.default_rng(7)
KICK = dict(D=1.0, C=.9, V=.62, L=0, K=0); LUN = dict(D=.55, C=.48, V=.30, L=0, K=0); BASS = dict(D=1.15, C=1.0, V=.7, L=.2, K=.3)
TAY = dict(D=.50, C=.40, V=.16, L=0, K=0); HAT = dict(D=.30, C=.24, V=.12, L=0, K=0); GIONG = dict(D=1.10, C=1.05, V=1.0, L=.92, K=1.0)
MOI_O = 4  # một ô nhịp 4 phách; mọi mép cắt nằm cùng một phách trong ô

def doc(f, sr=SR, kenh=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", str(kenh), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, kenh).copy()
def loc(x, kieu, f, bac=4): return sosfilt(butter(bac, f, kieu, fs=SR, output="sos"), x, axis=0).astype(np.float32)
def dat(dich, i, s, g):
    i = int(i); n = min(len(s), len(dich) - i)
    if i >= 0 and n > 0: dich[i:i + n] += s[:n, None] * g
def truc(d): return np.arange(int(d * SR)) / SR
def on(n): return rng.standard_normal(n).astype(np.float32)
def kick():
    t = truc(.30); f = 47 + 95 * np.exp(-t / .035) + 420 * np.exp(-t / .006); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .16)
    s += loc(on(len(t)), "high", 2500) * np.exp(-t / .004) * .25; s = np.tanh(2.2 * s) / np.tanh(2.2); s[-400:] *= np.linspace(1, 0, 400); return s.astype(np.float32)
def vo_tay():
    t = truc(.22); e = sum(np.exp(-np.maximum(0, t - d) / (.008 if d < .02 else .07)) * (t >= d) for d in (0, .011, .022)); return (loc(on(len(t)), "band", [900, 6500], 2) * e).astype(np.float32)
def hat(): t = truc(.12); return (loc(on(len(t)), "high", 7000) * np.exp(-t / .045)).astype(np.float32)

def do_phach(x, nhip):
    """Dò phách bằng quy hoạch động rồi làm mượt trong cửa sổ 17 phách."""
    sr, h, n = 22050, 128, 1024; w = np.hanning(n); k = (len(x) - n) // h; S = []
    for a in range(0, k, 8000): S.append(np.log1p(10 * np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, n)[a * h:min(k, a + 8000) * h:h] * w)[:, 1:220])).astype(np.float32))
    S = np.concatenate(S); d = np.maximum(0, S[3:] - S[:-3]); o = d[:, :6].sum(1) / 3 + d.mean(1); o = o - np.convolve(o, np.ones(87) / 87, "same"); o = np.maximum(o, 0) / o.std()
    r = sr / h; t = (np.arange(len(o)) + 3) / r + n / 2 / sr - .012; P = nhip * r; C = o.copy(); B = np.zeros(len(o), int) - 1; lo, hi = int(P * .8), int(P * 1.25); pen = -200 * np.log(np.arange(lo, hi) / P) ** 2
    for i in range(hi, len(o)): s = C[i - np.arange(lo, hi)] + pen; j = s.argmax(); C[i] += s[j]; B[i] = i - lo - j
    i = len(o) - int(P) + C[-int(P):].argmax(); b = []
    while i > 0: b.append(i); i = B[i]
    b = t[np.array(b[::-1])]; i = np.arange(len(b)); G = []
    for q in i: y = slice(max(0, q - 8), q + 9); G.append(np.polyval(np.polyfit(i[y], b[y], 1), q))
    G = np.array(G); print(len(G), "phách, nhịp giữa %.4f, lệch lớn nhất %.0f ms, lệch giữa %.0f ms" % (np.median(np.diff(G)), np.abs(G - b).max() * 1000, np.median(np.abs(G - b)) * 1000)); return G

def chon_pha(G, chu, moc):
    """Chọn phách trong ô sao cho mép cắt ít chém ngang chữ nhất."""
    tu = [(w["t0"], w["t1"]) for l in chu for w in l["words"] if w["t1"] - w["t0"] < 1.5]; diem = []
    for p in range(MOI_O):
        ds = [G[gan(G, t, p)] for t in moc]; diem.append((sum(max(0, min(t - a, b - t)) for t in ds for a, b in tu if a < t < b) + .05 * sum(abs(t - m) for t, m in zip(ds, moc)), p))
    print("pha:", [(round(float(d), 3), p) for d, p in diem]); return min(diem)[1]
def gan(G, t, p): i = np.arange(p, len(G), MOI_O); return int(i[np.abs(G[i] - t).argmin()])

def hoa_am(nen, G):
    sr = 11025; x = nen[::4].mean(1); F = np.fft.rfftfreq(16384, 1 / sr); m = (F > 130) & (F < 1500); p = (np.round(12 * np.log2(F[m] / 440)) % 12).astype(int); C = []
    for a, b in zip(G[:-2], G[2:]): y = x[int(a * sr):int(b * sr)]; v = np.bincount(p, np.abs(np.fft.rfft(y * np.hanning(len(y)), 16384))[m], 12) if len(y) > 64 else np.ones(12); v = v - v.mean(); C.append(v / (np.linalg.norm(v) + 1e-9))
    return np.array(C)
def tim_nen(C, suc, b, n, p, tranh):
    """Tìm đoạn nhạc nền hợp hoà âm với giọng ở phách b, đủ dày, không lấy chính nó."""
    nen = np.percentile(suc, 55); ds = []
    for a in range(p, len(C) - n, MOI_O):
        if a != b and a not in tranh and suc[a:a + n].mean() >= nen: ds.append((float(np.mean([C[b + k] @ C[a + k] for k in range(0, n, 2)])), a))
    ds.sort(reverse=True); print("  nền hợp:", [(round(s, 2), a) for s, a in ds[:4]]); return ds[0][1] if ds and ds[0][0] >= .72 else b

def cat(x, t0, t1):
    y = x[int(t0 * SR):int(t1 * SR)].copy(); m = int(.012 * SR); r = np.linspace(0, 1, m)[:, None]; y[:m] *= r; y[-m:] *= r[::-1]; return y
def vua(y, dai):
    if abs(len(y) - dai) > 90: q = np.linspace(0, len(y) - 1, dai); y = np.stack([np.interp(q, np.arange(len(y)), y[:, c]) for c in (0, 1)], 1).astype(np.float32)
    return np.pad(y[:dai], ((0, max(0, dai - len(y))), (0, 0)))

def xep(ch, G, voc, nen, chu):
    doan = ch["doan"]; p = chon_pha(G, chu, [t for d in doan for t in d[1:3]]); C = hoa_am(nen, G); tl = np.sqrt((nen.mean(1) ** 2)); suc = np.array([tl[int(a * SR):int(b * SR)].mean() for a, b in zip(G[:-1], G[1:])])
    V, N, L, D, ra, t0, da = [], [], [], [], [], 0, set()
    for k, a, b, kieu in doan:
        i, j = gan(G, a, p), min(gan(G, b, p), len(G) - 1); n = j - i; q = i
        if kieu == "tim": q = tim_nen(C, suc, i, n, p, da)
        elif kieu != "goc": q = gan(G, float(kieu), p)
        da.add(q); q = min(q, len(G) - 1 - n); moc = G[q:q + n + 1]; dai = int((moc[-1] - moc[0]) * SR); D.append((round(t0 / SR, 3), k)); L += list(t0 / SR + moc[:-1] - moc[0])
        print(f"{k} ra {t0 / SR:6.1f}s, giọng {G[i]:.1f}-{G[j]:.1f}, nền từ {G[q]:.1f}, {n} phách")
        N.append(vua(cat(nen, moc[0], moc[-1]), dai)); V.append(vua(cat(voc, G[i], G[j]), dai) * GIONG[k]); tle = dai / SR / (G[j] - G[i]); dich = lambda t: round(max(0, t0 / SR + (t - G[i]) * tle), 2)
        for l in chu:
            w = [x for x in l["words"] if G[i] - .25 <= x["t0"] < G[j] - .1]
            if w and len(w) >= len(l["words"]) / 2: ra.append(dict(text=l["text"], t0=dich(w[0]["t0"]), t1=dich(w[-1]["t1"]), words=[dict(w=x["w"], t0=dich(x["t0"]), t1=dich(x["t1"]), p=x["p"]) for x in l["words"]]))
        t0 += dai
    return np.concatenate(V), np.concatenate(N), np.array(L), D, ra

def trong(M, L, D, N):
    """Lớp trống chồng thêm và đường nhún theo kick."""
    H = np.append(np.diff(L), np.median(np.diff(L))); loai = lambda t: [k for a, k in D if t >= a - .05][-1]; lop, lun = np.zeros((M, 2), np.float32), np.ones(M, np.float32); K, T, C = kick(), vo_tay(), hat()
    sn = np.abs(loc(N.mean(1), "band", [1500, 5000])); v = np.array([sn[int(t * SR):int((t + .06) * SR)].mean() for t in L]); m = np.array([loai(t) in "VDC" for t in L]); le = int(np.median(v[1::2][m[1::2]]) > np.median(v[0::2][m[0::2]])); dau = [int(np.abs(L - a).argmin()) for a, k in D if k == "D" and a > 1]
    for i, (t, p) in enumerate(zip(L, H)):
        k = loai(t); a = int(t * SR)
        if i + 1 in dau: continue  # hụt một phách trước khi bung
        if KICK[k]: dat(lop, a, K, KICK[k] * .62); n = int(p * SR); q = min(n, M - a); lun[a:a + q] = (1 - LUN[k] * (1 - np.clip(np.arange(n) / (n * .55), 0, 1) ** 1.5))[:q]
        if TAY[k] and i % 2 == le: dat(lop, a, T, TAY[k])
        if HAT[k]: dat(lop, a + p * SR / 2, C, HAT[k])
        if k == "D": [dat(lop, a + p * SR * f, C, .10) for f in (.25, .75)]
    for i in dau:
        for j in range(max(0, i - 4), i):
            c = 2 if j < i - 2 else 4
            for q in range(c): dat(lop, (L[j] + H[j] * q / c) * SR, T, .12 + .22 * (j + q / c - i + 4) / 4)
    return lop, lun, loai

def tron(V, N, L, D, he_tram, muc_tieu):
    M = len(V); lop, lun, loai = trong(M, L, D, N); bang = lambda f: np.array([f(loai(x / 100)) for x in range(int(M / SR * 100) + 2)], np.float32).repeat(SR // 100)[:M]; muc = tb(bang(lambda k: BASS[k]), int(.05 * SR))
    tram = loc(N.mean(1), "low", 140); tram /= np.percentile(np.abs(tram), 99); day = np.tanh(3.2 * tram); day = .24 * loc(day, "low", 95) + .80 * loc(day, "band", [95, 330], 2) + .55 * loc(day, "band", [330, 1100], 2)
    nhac = loc(N, "high", 110, 2) * lun[:, None] * 1.05 + (day * muc * lun ** 1.6)[:, None] * .26 * he_tram + loc(lop, "high", 62, 2) * .55 * he_tram ** .5
    tre = lambda ms: np.roll(V.mean(1), int(ms * SR / 1000)); giong = V + np.stack([tre(17), tre(24)], 1) * (bang(lambda k: float(k in "CD")) * .55)[:, None]; giong = loc(giong, "high", 140, 2); giong += loc(giong, "band", [2200, 5500], 2) * .25
    e = np.sqrt(np.maximum(tb(giong.mean(1) ** 2, 2205), 0)); giong *= np.clip((.092 / np.maximum(e, 1e-4)) ** .35, .6, 1.5)[:, None]
    hat_ = e > np.percentile(e, 60); R = lambda x: float(np.sqrt((loc(x.mean(1), "band", [300, 3400])[hat_] ** 2).mean())); d = 20 * np.log10(R(giong) / R(nhac)); g = 10 ** ((muc_tieu - d) / 20); print("giọng so nhạc trước chỉnh %.1f dB, chỉnh về %.1f dB" % (d, muc_tieu)); return nhac + giong * g

def main(tep, vao, ra):
    ch = json.load(open(tep, encoding="utf-8")); vao, ra = Path(vao), Path(ra); ra.mkdir(exist_ok=True); so = ch["so"]; voc, nen = doc(vao / f"vocals-{so}.mp3"), doc(vao / f"no_vocals-{so}.mp3"); M = min(len(voc), len(nen)); voc, nen = voc[:M], nen[:M]
    chu = json.load(open(vao / f"loi-{so}.json", encoding="utf-8"))["lines"]; G = do_phach((voc + nen)[::2].mean(1), ch["nhip"]); V, N, L, D, loi = xep(ch, G, voc, nen, chu); x = tron(V, N, L, D, ch.get("he_tram", 1.0), ch.get("giong_db", 6.0))
    x = x / np.sqrt((x ** 2).mean()) * .25; x = np.where(np.abs(x) > .5, np.sign(x) * (.5 + .42 * np.tanh((np.abs(x) - .5) / .42)), x); dai = len(x) / SR
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", f"highpass=f=35,lowpass=f=17000,alimiter=limit=0.75:attack=2:release=40:level=0,afade=t=out:st={dai - 1.5:.2f}:d=1.5", "-b:a", "320k", str(ra / (ch["ten"] + ".mp3"))], input=x.astype(np.float32).tobytes(), check=True)
    np.save(ra / f"luoi-{so}.npy", L); json.dump(dict(lines=loi), open(ra / f"loi-phoi-{so}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); json.dump(D, open(ra / f"doan-{so}.json", "w")); print(round(dai, 1), "giây"); [print("LOI", l["t0"], l["t1"], l["text"]) for l in loi]
if __name__ == "__main__": main(*sys.argv[1:4])
