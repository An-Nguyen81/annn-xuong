#!/usr/bin/env python3
"""Khung MV 0 credit: Qwen-Image-Edit-2511 tren HF ZeroGPU (Apache 2.0). 24/12/2026 Giam doc MMO.
Doc khung_hf.json -> canh chua co khung (clip-mv/khung) va chua co trong release mv-khung-hf -> sua tu khung goc da QC -> day len mv-khung-hf.
Khong dua thang vao clip-mv: Giam doc cham >= 9/10 roi moi chep. Het quota GPU (HF bao 's requested vs. s left') thi dung, lan sau chay tiep."""
import json, os, re, shutil, sys, urllib.request
from gradio_client import Client, handle_file
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from day_mv import D, R, sh
REL = "mv-khung-hf"
# 24/12 19:41: Space dau bao "RuntimeError" ca 2 khung -> thu lan luot, Space loi thi doi Space ke (dict tham so loc theo ten Space bao)
# 25/12: FLUX.2-klein chay duoc (C15, C19); Qwen-Fast luon RuntimeError, Qwen goc doi 360s GPU (qua han muc) -> FLUX dung dau
SPS = [("black-forest-labs/FLUX.2-klein-4B", "/generate", "input_images"), ("linoyts/Qwen-Image-Edit-2511-Fast", "/infer", "images"),
       ("Qwen/Qwen-Image-Edit-2511", "/infer", "images")]
TEN = lambda c: c["id"] + (f"_v{c['lan']}" if c.get("lan") else "")  # "lan": khung cu bi Giam doc bo -> lam ban moi, khong xoa ban cu
cfg = json.load(open(f"{D}/khung_hf.json", encoding="utf-8"))
if sh("gh", "release", "view", REL, ok=True)[0]:
    sh("gh", "release", "create", REL, "--prerelease", "-t", "Khung MV lam bang Qwen-Image-Edit (HF, 0 credit) - cho Giam doc QC", "-n", "Dat >= 9/10 moi chep sang clip-mv/khung")
da = {a["name"].rsplit(".", 1)[0] for a in json.loads(sh("gh", "release", "view", REL, "--json", "assets")[1])["assets"]}
sh("git", "fetch", "-q", "--depth", "1", "origin", "clip-mv")
co = {os.path.basename(x).rsplit(".", 1)[0]: os.path.basename(x) for x in sh("git", "ls-tree", "-r", "--name-only", "FETCH_HEAD")[1].split() if x.startswith("khung/")}
viec = [c for c in cfg["canh"] if c["id"] not in co and TEN(c) not in da and all(g in co for g in c["goc"])][:cfg["toi_da_moi_lan"]]
print("khung can lam:", [c["id"] for c in viec], flush=True)
if not viec: sys.exit(0)
def tep(v):
    if isinstance(v, str): return v if os.path.isfile(v) else None
    for x in (v.values() if isinstance(v, dict) else v if isinstance(v, (list, tuple)) else []):
        f = tep(x)
        if f: return f
os.makedirs("rk", exist_ok=True); kh = {}; moi = []
for s in viec:
    try:
        anh = []
        for g in s["goc"]:
            p = f"rk/goc_{co[g]}"
            if not os.path.exists(p): urllib.request.urlretrieve(f"https://raw.githubusercontent.com/{R}/clip-mv/khung/{co[g]}", p)
            anh.append({"image": handle_file(p), "caption": None})
        f, ghi = None, []
        for sp, api0, kanh in SPS:
            ten = set()
            try:
                if sp not in kh: kh[sp] = Client(sp, token=os.environ["HF_TOKEN"].strip(), verbose=False)
                c = kh[sp]; ep = c.view_api(return_format="dict", print_info=False)["named_endpoints"]
                api = api0 if api0 in ep else next(x for x in ep if any(q["parameter_name"] == "prompt" for q in ep[x]["parameters"]))
                ten = {q["parameter_name"] for q in ep[api]["parameters"]}
                kw = {kanh: anh, "prompt": s["prompt"] + cfg["duoi"], "seed": 42, "randomize_seed": False, "height": 576, "width": 1024,
                      "mode_choice": "Distilled (4 steps)", "num_inference_steps": 4 if "klein" in sp else 8, "guidance_scale": 1.0, "prompt_upsampling": False}
                f = tep(c.predict(**{k: v for k, v in kw.items() if k in ten}, api_name=api))
                if f: print("  dung Space", sp, flush=True); break
                ghi.append(f"{sp}: khong tra file")
            except Exception as e2:
                m2 = f"{type(e2).__name__}: {e2}"; ghi.append(f"{sp}: {m2[:200]}"); print("  ", sp, "tham so", sorted(ten), "->", m2[:300], flush=True)
                if re.search(r"requested vs\. \d+s left|quota|exceeded", m2, re.I): raise
        if not f: raise RuntimeError(" | ".join(ghi))
        o = f"rk/{TEN(s)}{os.path.splitext(f)[1] or '.png'}"; shutil.copy(f, o)
        sh("gh", "release", "upload", REL, o, "--clobber"); moi.append(TEN(s)); print("xong", TEN(s), flush=True)
    except Exception as e:
        m = f"{type(e).__name__}: {e}"; print("loi", s["id"], m[:300], flush=True)
        if re.search(r"requested vs\. \d+s left|quota|exceeded", m, re.I): break
print("moi:", moi)
with open(os.environ.get("GITHUB_OUTPUT", os.devnull), "a") as g: g.write(f"khung_moi={' '.join(moi)}\n")
