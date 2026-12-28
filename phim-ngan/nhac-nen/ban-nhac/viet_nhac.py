"""Viet giai dieu (ABC) cho loi tieng Viet: cao do di theo dau thanh, moi tieng mot not."""
import json, re, sys, unicodedata
POOL = {67: "G", 69: "A", 71: "B", 74: "d", 76: "e", 79: "g"}
DICH = {"huyen": (67, 69), "nang": (67, 69), "hoi": (69, 71), "ngang": (71, 74), "nga": (76, 79), "sac": (76, 79)}
BAC = {"huyen": 0, "nang": 0, "hoi": 1, "ngang": 2, "nga": 3, "sac": 3}
DAU = {"\u0300": "huyen", "\u0301": "sac", "\u0303": "nga", "\u0309": "hoi", "\u0323": "nang"}
HOP_AM = {"G": (67, 71, 74, 79), "Em": (67, 71, 76, 79), "C": (67, 76, 79), "D": (69, 74), "Am": (69, 76)}
VONG = {"chorus": ["G", "Em", "C", "D"], "verse": ["G", "C", "Em", "D"], "bridge": ["Em", "C", "G", "D"]}
CHU_KET = {71: 0, 74: 0}

def thanh(t):
    return next((DAU[c] for c in unicodedata.normalize("NFD", t) if c in DAU), "ngang")

def nhip(n):
    return {4: [4, 4, 4, 3], 5: [4, 4, 4, 4, 8], 6: [4, 4, 4, 4, 4, 8], 7: [4, 4, 4, 4, 4, 4, 6], 8: [4] * 7 + [3]}[n]

def giai_dieu(tieng, hop, truoc, lech):
    T = [thanh(t) for t in tieng]
    best = {p: ((abs(p - truoc) * .15 if truoc else 0), [p]) for p in DICH[T[0]]}
    for i in range(1, len(T)):
        moi = {}
        for p in DICH[T[i]]:
            ds = []
            for q, (c, d) in best.items():
                db, dp = BAC[T[i]] - BAC[T[i - 1]], p - q
                if (db > 0 and dp <= 0) or (db < 0 and dp >= 0): continue
                c2 = c + abs(dp) * .3 + (0 if p in HOP_AM[hop] or i % 2 else 1.2) + (.5 if db == 0 and dp == 0 and lech else 0)
                ds.append((c2, d + [p]))
            if ds: moi[p] = min(ds)
        best = moi
        assert best, (tieng, i)
    return min(best.values())[1]

def viet(loi, bpm):
    doan = [(m[1], m[2].strip().split("\n")) for m in re.finditer(r"\[(\w+)\]\n(.*?)(?=\n\[|\Z)", loi, re.S)]
    ra = [f'X:1\nT:\nM:4/4\nL:1/16\nQ:1/4={bpm}\nV: Vocal clef=treble name="Vocal Melody" snm="Vocal"\nV: Ins clef=treble name="Ins Melody" snm="Inst."\nK:G']
    o = 0; khung = []; dau = [0]
    def khoi(ten, v, n): ra.append(f"% {ten}\nV: Vocal\n{v}\nV: Ins\n{n}")
    for k, (ten, dong) in enumerate(doan):
        vs, ns, truoc = [], [], None
        for j, d in enumerate(dong):
            tieng = re.findall(r"\w+", d); hop = VONG[ten][j % 4]; nh = nhip(len(tieng))
            cao = giai_dieu(tieng, hop, truoc, k % 2); truoc = cao[-1]
            khung.append((d, [(t, POOL[c]) for t, c in zip(tieng, cao)]))
            s, dem = f'"{hop}"', 0
            for c, l in zip(cao, nh):
                s += POOL[c] + str(l); dem += l
                if dem % 16 == 0: s += "|"
            if dem % 16: s += f"z{16 - dem % 16}|"
            vs.append(s); ns.append("z16|" * ((dem + 15) // 16)); o += (dem + 15) // 16
        khoi(ten, "".join(vs), "".join(ns))
        if k < len(doan) - 1:
            nghi = (4 if k % 2 else 2) if len(loi.split()) < 260 and bpm > 120 else 1
            khoi("instrumental", "z16|" * nghi, "".join((['"G"G2B2d2e2d4B4|', '"D"A2B2d2B2A8|'] * 2)[:nghi]))
            o += nghi
    khoi("outro", "z16|z16|", '"C"e2d2B2d2e4g4|"G"d4B4G8|'); o += 2
    return "\n".join(ra) + "\n", o, round(o * 240 / bpm, 1), khung

if __name__ == "__main__":
    for ten, f in (("THU-XUC-XAC", "D:/MMO Tài Liệu/06_ANTIGRAVITY_VIDEO/_sang-tac/xuc-xac-xuc-xe/nhac/loi.json"), ("THU-MOT-CAI-CHEN-V2", "D:/MMO Tài Liệu/06_ANTIGRAVITY_VIDEO/_sang-tac/mot-cai-chen/nhac/loi_v2.json")):
        j = json.load(open(f, encoding="utf-8")); abc, o, s, kh = viet(j["lyrics"], j["bpm"])
        open(f"abc/{ten}.abc", "w", encoding="utf-8", newline="\n").write(abc); print(ten, j["bpm"], o, "o nhip", s, "giay")
        for d, c in kh[:12]: print("  ", " ".join(f"{t}:{n}" for t, n in c))
        o_v = {"Vocal": 0, "Ins": 0}; ai = None
        for g in abc.split("K:G\n")[1].splitlines():
            if g.startswith("V: "): ai = g[3:]; continue
            if g.startswith("%"): continue
            for b in g.rstrip("|").split("|"):
                b = re.sub(r'"[^"]*"', "", b); assert re.fullmatch(r"([A-Ga-gz]\d+)+", b) and sum(map(int, re.findall(r"\d+", b))) == 16, b
                o_v[ai] += 1
        assert o_v["Vocal"] == o_v["Ins"] == o, o_v; print("   du nhip", o_v)
