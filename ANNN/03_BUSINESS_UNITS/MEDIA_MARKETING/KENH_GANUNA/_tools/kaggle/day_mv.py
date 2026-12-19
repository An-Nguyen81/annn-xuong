#!/usr/bin/env python3
"""MV Tet -> Wan tren Kaggle, KHONG ngoi cho (18/12/2026: kernel xep hang T4 > 5h30 lam lan chay 50215388796 do, 0 clip).
Moi lan goi: xem trang thai kernel -> dang xep hang/chay: thoat ngay | xong/loi: lay clip -> con canh co khung ma chua co clip: day lan moi.
Trang thai luu o release mv-wan, file trang_thai.json. In ra GITHUB_OUTPUT: moi=<ten clip>, tin=<noi dung bao Telegram>."""
import glob, hashlib, json, os, re, shutil, subprocess, sys, time
D = os.path.dirname(os.path.abspath(__file__)); U = os.environ.get("KAGGLE_USERNAME", ""); KN = f"{U}/ganuna-mv-wan"
GPU = os.environ.get("GPU") or "NvidiaTeslaT4"; R = os.environ.get("GITHUB_REPOSITORY", "An-Nguyen81/annn-xuong")
def sh(*a, ok=False):
    r = subprocess.run(a, capture_output=True, text=True); o = r.stdout + r.stderr
    if r.returncode and not ok: print(o); sys.exit(f"::error::loi lenh {a[0]} {a[1]}")
    return r.returncode, o
def da_xong():
    """clip dat o goc nhanh clip-mv (vua fetch -> FETCH_HEAD), tru clip con logo phan mem"""
    logo = set(json.load(open(f"{D}/canh_mv.json", encoding="utf-8")).get("clip_logo", {}).values())
    return {x.split()[3][:-4] for x in sh("git", "ls-tree", "FETCH_HEAD")[1].splitlines() if x.endswith(".mp4") and x.split()[2] not in logo}
def phim():
    """canh phim GNN-001 da co clip tren nhanh clip-phim -> {GNN_S16, ...}"""
    if sh("git", "fetch", "-q", "--depth", "1", "origin", "clip-phim", ok=True)[0]: return set()
    return {"GNN_" + os.path.basename(x)[:3] for x in sh("git", "ls-tree", "-r", "--name-only", "FETCH_HEAD")[1].split() if re.fullmatch(r"gnn001/S\d\d\w?\.mp4", x)}
def chon(canh, khung_moi, clip_veo, da_wan):
    """-> [{id,url,prompt}] : khung moi (nhanh clip-mv/khung) uu tien hon khung cu."""
    ra = []
    for ma, pr in canh["canh"].items():
        i = f"{ma}_wan{canh.get('lan', {}).get(ma, '')}"
        if i in da_wan or (ma in clip_veo and ma not in canh["so_sanh"]) or ma in canh.get("chi_veo", []): continue
        if ma in khung_moi: url = f"https://raw.githubusercontent.com/{R}/clip-mv/khung/{khung_moi[ma]}"
        elif ma in canh.get("khung_url", {}): url = canh["khung_url"][ma]
        elif ma in canh["khung_cu"]: url = f"https://github.com/{R}/releases/download/mv-khung/{canh['khung_cu'][ma]}"
        else: continue
        ra.append({"id": i, "url": url, "prompt": pr})
    return ra[:canh["toi_da_moi_lan"]]
def quyet(tt, viec, st, gio_cho, bam):
    """-> 'cho' | 'day' | 'het' | 'bo' (cung 1 bo canh hong 2 lan thi bo, khong day lap)."""
    if st == "DANG" and gio_cho < 24: return "cho"
    if not viec: return "het"
    if tt.get("bam") == bam and tt.get("lan", 0) >= 2: return "bo"
    return "day"
def main():
    ra = lambda k, v: open(os.environ["GITHUB_OUTPUT"], "a").write(f"{k}={v}\n") if os.environ.get("GITHUB_OUTPUT") else print(k, "=", v)
    if sh("gh", "release", "view", "mv-wan", ok=True)[0]:
        sh("gh", "release", "create", "mv-wan", "--prerelease", "-t", "Clip MV Tet lam bang Wan 2.2 (Kaggle, 0 credit Flow)", "-n", "Khung Flow -> Wan 2.2 TI2V-5B tren Kaggle T4")
    sh("gh", "release", "download", "mv-wan", "-p", "trang_thai.json", "--clobber", ok=True)
    tt = json.load(open("trang_thai.json")) if os.path.exists("trang_thai.json") else {"day_luc": 1797563586, "bam": "", "lan": 1, "lay": False}  # kernel ban 1: 18/12 10:13 VN
    _, s = sh("kaggle", "kernels", "status", KN, ok=True); print(s.strip()[-300:])
    st = "DANG" if re.search("queued|running", s, re.I) else "XONG" if re.search("complete|error|cancel", s, re.I) else None
    if st is None: sys.exit("::error::khong doc duoc trang thai Kaggle")
    gio = (time.time() - tt["day_luc"]) / 3600; print(f"trang thai {st}, da day {gio:.1f} gio")
    moi, tin = [], ""
    if st == "XONG" and not tt.get("lay"):
        os.makedirs("ra", exist_ok=True); sh("kaggle", "kernels", "output", KN, "-p", "ra", ok=True)
        for f in glob.glob("ra/*.log"):
            try: L = "".join(x.get("data", "") for x in json.load(open(f)))
            except Exception: L = open(f, errors="ignore").read()
            print("\n".join(l for l in L.splitlines() if re.search(r"MODEL|VRAM|DA CO|XONG|TONG|Error|OOM", l))[-3500:])
        moi = sorted(glob.glob("ra/clip/*.mp4"))
        if moi:
            _, j0 = sh("gh", "release", "view", "mv-wan", "--json", "assets"); co0 = {a["name"] for a in json.loads(j0)["assets"]}
            moi = [f for f in moi if os.path.basename(f) not in co0]  # HF da lam canh nay roi: giu ban dau, khong de len
            if moi: sh("gh", "release", "upload", "mv-wan", *moi)
            tt["bam"], tt["lan"] = "", 0
        tt["lay"] = True; print("SO CLIP", len(moi))
    _, j = sh("gh", "release", "view", "mv-wan", "--json", "assets"); da = {a["name"].rsplit(".", 1)[0] for a in json.loads(j)["assets"]}
    sh("git", "fetch", "-q", "--depth", "1", "origin", "clip-mv"); _, l = sh("git", "ls-tree", "-r", "--name-only", "FETCH_HEAD")
    khung = {os.path.basename(x).rsplit(".", 1)[0]: os.path.basename(x) for x in l.split() if x.startswith("khung/") and x.lower().endswith((".jpg", ".png"))}
    veo = da_xong() | phim()
    viec = chon(json.load(open(f"{D}/canh_mv.json", encoding="utf-8")), khung, veo, da)[3:]  # 3 canh dau de HF lam (mv-hf-wan) -> 2 tool khong lam trung
    bam = hashlib.md5(json.dumps(viec).encode()).hexdigest()[:10]; q = quyet(tt, viec, st, gio, bam)
    print("canh san sang:", [v["id"] for v in viec], "->", q)
    if q == "day":
        os.makedirs("kk", exist_ok=True); t = open(f"{D}/chay_mv.py", encoding="utf-8").read(); n = re.sub(r"(?m)^VIEC = None.*$", lambda m: "VIEC = " + repr(viec), t)
        assert n != t, "khong thay duoc VIEC"
        open("kk/chay.py", "w", encoding="utf-8").write(n)
        json.dump({"id": KN, "title": "ganuna-mv-wan", "code_file": "chay.py", "language": "python", "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
                   "machine_shape": GPU, "dataset_sources": [], "competition_sources": [], "kernel_sources": []}, open("kk/kernel-metadata.json", "w"))
        _, o = sh("kaggle", "kernels", "push", "-p", "kk"); print(o)
        if "successfully pushed" not in o: sys.exit("::error::Kaggle tu choi (het han muc GPU tuan?)")
        tt = {"day_luc": int(time.time()), "lan": tt["lan"] + 1 if tt.get("bam") == bam else 1, "bam": bam, "lay": False, "dang": [v["id"] for v in viec]}
    elif q == "bo" and not tt.get("bao"):
        tt["bao"] = True; tin = "Kaggle Wan MV: 2 lan lien tiep khong ra clip, da tu dung. Giam doc MMO se xem log."
    json.dump(tt, open("trang_thai.json", "w")); sh("gh", "release", "upload", "mv-wan", "trang_thai.json", "--clobber")
    ra("moi", " ".join(moi)); ra("tin", tin)
if __name__ == "__main__":
    if "--tu-kiem" in sys.argv:
        c = json.load(open(f"{D}/canh_mv.json", encoding="utf-8")); v = chon(c, {"T2_C05": "T2_C05.jpg", "T2_C03": "T2_C03.jpg"}, {"T1_C03", "T1_C01"}, {"T1_C04_wan" + str(c["lan"].get("T1_C04", ""))} | {f"GNN_S{i}_wan" for i in range(18, 22)})
        assert [x["id"] for x in v] == ["T1_C17_wan", "GNN_S17_wan", "T2_C05_wan"], v
        assert quyet({}, v, "DANG", 9, "a") == "cho" and quyet({}, v, "DANG", 25, "a") == "day" and quyet({"bam": "a", "lan": 2}, v, "XONG", 1, "a") == "bo" and quyet({}, [], "XONG", 1, "a") == "het"
        print("OK")
    else: main()
