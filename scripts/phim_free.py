#!/usr/bin/env python3
"""Phim ngan 9:16 bang cong cu mien phi, chay tren GitHub Actions (khong can may An).
Moi luot: ve khung con thieu (FLUX) -> khung thanh clip (Wan, loi thi LTX) -> luu release phim-<ten> -> ghi moi.txt de workflow gui Telegram.
Het han muc thi dung, luot sau lam tiep. Khong doi token, khong lach han muc."""
import json, os, re, shutil, subprocess, sys
from pathlib import Path
HET = re.compile(r"quota|exceeded|requested vs|runs limit", re.I)
FLUX, WAN, LTX = "black-forest-labs/FLUX.2-klein-4B", "zerogpu-aoti/wan2-2-fp8da-aoti-faster", "Lightricks/LTX-2.5"
DUOI = ", 3D animated film, keep the exact same characters, faces, hair and clothes as the first frame, the main gesture happens immediately, all characters stay inside the frame, no text"

def ma(c): return c["id"] + (f"_v{c['lan']}" if c.get("lan") else "")

def viec(canh, da, toi_da):
    """-> [(loai, canh)]: canh nao co khung ma chua co clip thi lam clip truoc, roi moi ve khung moi."""
    clip = [("clip", c) for c in canh if f"{ma(c)}_khung" in da and f"{ma(c)}_clip" not in da]
    khung = [("khung", c) for c in canh if f"{ma(c)}_khung" not in da]
    return (clip[:1] + khung + clip[1:])[:toi_da]

def khung_san(g, canh):
    """Khung da duyet dat san trong phim-ngan/<ten>/khung/<ma>.jpg: dung luon, khong ve lai."""
    return {f"{ma(c)}_khung": f for c in canh if (f := g / "khung" / f"{ma(c)}.jpg").is_file()}

def tep(v):
    if isinstance(v, str): return v if Path(v).is_file() else None
    for x in (v.values() if isinstance(v, dict) else v if isinstance(v, (list, tuple)) else []):
        f = tep(x)
        if f: return f

def goi(space, dat, uu_tien):
    from gradio_client import Client
    c = Client(space, token=os.environ.get("HF_TOKEN", "").strip() or None, verbose=False)
    ep = c.view_api(return_format="dict", print_info=False)["named_endpoints"]
    api = next((a for a in uu_tien if a in ep), None) or next(a for a in ep if any(p["parameter_name"] == "prompt" for p in ep[a]["parameters"]))
    f = tep(c.submit(**dat({p["parameter_name"] for p in ep[api]["parameters"]}), api_name=api).result(timeout=600))
    if not f: raise RuntimeError(f"{space} khong tra tep")
    return f

def ve_khung(d, c, goc):
    from gradio_client import handle_file
    kw = {"prompt": f"{d['khoa']} SCENE: {c['khung']}", "input_images": [{"image": handle_file(goc), "caption": None}], "seed": 42 + c.get("lan", 0), "randomize_seed": False,
          "width": 1024 if d.get("ngang") else 576, "height": 576 if d.get("ngang") else 1024, "mode_choice": "Distilled (4 steps)", "num_inference_steps": 4, "guidance_scale": 1.0, "prompt_upsampling": False}
    return goi(FLUX, lambda co: {k: v for k, v in kw.items() if k in co}, ["/infer"])

def lam_clip(c, khung):
    from gradio_client import handle_file
    def dat(co):
        kw = {}
        for p in co:
            if "image" in p and "end" not in p and "last" not in p: kw[p] = handle_file(khung)
            elif p in ("prompt", "input_prompt"): kw[p] = c["dong"] + DUOI
            elif "duration" in p: kw[p] = c.get("giay", 3.5)  # canh cat nhanh chi can 2-3,5 giay
            elif p == "steps": kw[p] = 4  # Lightning LoRA duoc lam cho 4 buoc; giao dien mac dinh 6, ton gap ruoi han muc
            elif p == "randomize_seed": kw[p] = False
            elif p == "seed": kw[p] = 42 + c.get("lan", 0)
        return kw
    try: return goi(WAN, dat, ["/generate_video"])
    except Exception as e:
        if HET.search(str(e)): raise
        print("Wan loi, thu LTX:", str(e)[:200], flush=True); return goi(LTX, dat, ["/generate_video"])

def gh(*a, ok=False):
    r = subprocess.run(["gh", *a], capture_output=True, text=True)
    if r.returncode and not ok: sys.exit(f"::error::gh {a[1]}: {r.stderr[:300]}")
    return r

def main(ten):
    g = Path("phim-ngan") / ten; d = json.loads((g / "phim.json").read_text(encoding="utf-8")); rel = f"phim-{ten}"
    if gh("release", "view", rel, ok=True).returncode:
        gh("release", "create", rel, "--prerelease", "-t", f"Phim ngan {ten} - khung va clip, cho An duyet", "-n", "Lam bang cong cu mien phi. Chua dang.")
    co = {Path(a["name"]).stem: a["name"] for a in json.loads(gh("release", "view", rel, "--json", "assets").stdout)["assets"]}
    san = khung_san(g, d["canh"]); ds = viec(d["canh"], {**co, **san}, d.get("toi_da_moi_lan", 4))
    if d.get("chi_khung"): ds = [x for x in ds if x[0] == "khung"]  # chua duyet khung thi khong quay
    Path("ra").mkdir(exist_ok=True); moi, hong, het = [], [], False
    print("viec:", [(l, ma(c)) for l, c in ds], flush=True)
    for loai, c in ds:
        n = f"{ma(c)}_{loai}"
        try:
            if loai == "khung": f = ve_khung(d, c, str(g / d["goc"]))
            else:
                kh = san.get(f"{ma(c)}_khung")
                if not kh: k = co[f"{ma(c)}_khung"]; gh("release", "download", rel, "-p", k, "-D", "ra", "--clobber"); kh = f"ra/{k}"
                f = lam_clip(c, str(kh))
            o = f"ra/{n}{Path(f).suffix or '.mp4'}"; shutil.copy(f, o); gh("release", "upload", rel, o, "--clobber"); moi.append(o); print("XONG", n, flush=True)
        except Exception as e:
            print("LOI", n, str(e)[:300], flush=True)
            if HET.search(str(e)): print("Het luot mien phi, luot sau lam tiep"); het = True; break
            hong.append(n)
    return moi, hong, het

def chay_het(tens):
    """Lam lan luot tung phim theo thu tu uu tien; het luot mien phi thi dung."""
    moi, hong = [], []
    for ten in tens:
        m, h, het = main(ten); moi += m; hong += h
        if het: break
    Path("moi.txt").write_text("\n".join(moi), encoding="utf-8")
    if hong and not moi: sys.exit(f"::error::khong ra san pham nao, hong: {hong}")

if __name__ == "__main__": chay_het(sys.argv[1:])
