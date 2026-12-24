#!/usr/bin/env python3
"""Khung MV 0 credit: Qwen-Image-Edit-2511 tren HF ZeroGPU (Apache 2.0). 24/12/2026 Giam doc MMO.
Doc khung_hf.json -> canh chua co khung (clip-mv/khung) va chua co trong release mv-khung-hf -> sua tu khung goc da QC -> day len mv-khung-hf.
Khong dua thang vao clip-mv: Giam doc cham >= 9/10 roi moi chep. Het quota GPU (HF bao 's requested vs. s left') thi dung, lan sau chay tiep."""
import json, os, re, shutil, sys, urllib.request
from gradio_client import Client, handle_file
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from day_mv import D, R, sh
SP, REL = "linoyts/Qwen-Image-Edit-2511-Fast", "mv-khung-hf"
cfg = json.load(open(f"{D}/khung_hf.json", encoding="utf-8"))
if sh("gh", "release", "view", REL, ok=True)[0]:
    sh("gh", "release", "create", REL, "--prerelease", "-t", "Khung MV lam bang Qwen-Image-Edit (HF, 0 credit) - cho Giam doc QC", "-n", "Dat >= 9/10 moi chep sang clip-mv/khung")
da = {a["name"].rsplit(".", 1)[0] for a in json.loads(sh("gh", "release", "view", REL, "--json", "assets")[1])["assets"]}
sh("git", "fetch", "-q", "--depth", "1", "origin", "clip-mv")
co = {os.path.basename(x).rsplit(".", 1)[0]: os.path.basename(x) for x in sh("git", "ls-tree", "-r", "--name-only", "FETCH_HEAD")[1].split() if x.startswith("khung/")}
viec = [c for c in cfg["canh"] if c["id"] not in co and c["id"] not in da and all(g in co for g in c["goc"])][:cfg["toi_da_moi_lan"]]
print("khung can lam:", [c["id"] for c in viec], flush=True)
if not viec: sys.exit(0)
def tep(v):
    if isinstance(v, str): return v if os.path.isfile(v) else None
    for x in (v.values() if isinstance(v, dict) else v if isinstance(v, (list, tuple)) else []):
        f = tep(x)
        if f: return f
os.makedirs("rk", exist_ok=True); c = None; moi = []
for s in viec:
    try:
        anh = []
        for g in s["goc"]:
            p = f"rk/goc_{co[g]}"
            if not os.path.exists(p): urllib.request.urlretrieve(f"https://raw.githubusercontent.com/{R}/clip-mv/khung/{co[g]}", p)
            anh.append({"image": handle_file(p), "caption": None})
        c = c or Client(SP, token=os.environ["HF_TOKEN"].strip(), verbose=False)
        ep = c.view_api(return_format="dict", print_info=False)["named_endpoints"]; api = "/infer" if "/infer" in ep else list(ep)[0]
        ten = {p["parameter_name"] for p in ep[api]["parameters"]}
        kw = dict(images=anh, prompt=s["prompt"] + cfg["duoi"], seed=42, randomize_seed=False, height=576, width=1024)
        f = tep(c.predict(**{k: v for k, v in kw.items() if k in ten}, api_name=api))
        if not f: raise RuntimeError("Space khong tra file anh")
        o = f"rk/{s['id']}{os.path.splitext(f)[1] or '.png'}"; shutil.copy(f, o)
        sh("gh", "release", "upload", REL, o, "--clobber"); moi.append(s["id"]); print("xong", s["id"], flush=True)
    except Exception as e:
        m = str(e); print("loi", s["id"], m[:300], flush=True)
        if re.search(r"requested vs\. \d+s left|quota|exceeded", m, re.I): break
print("moi:", moi)
with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a") as g: g.write(f"khung_moi={' '.join(moi)}\n")
