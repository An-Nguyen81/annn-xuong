#!/usr/bin/env python3
"""MV Tet -> Wan 2.2 A14B tren HF ZeroGPU (mien phi, token HF co san). Chon canh giong day_mv.py; het quota thi dung, hom sau chay tiep."""
import io, json, os, re, shutil, subprocess, sys, time, urllib.request
from PIL import Image
from gradio_client import Client, handle_file
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from day_mv import D, R, chon, da_xong, phim, sh
SP = "zerogpu-aoti/wan2-2-fp8da-aoti-faster"
DUOI = ", 3D Pixar style animated film, keep the exact same characters, faces, hair and clothes as the first frame, smooth expressive character animation, static camera, all characters stay inside the frame for the whole shot, festive Vietnamese Tet"
if sh("gh", "release", "view", "mv-wan", ok=True)[0]:
    sh("gh", "release", "create", "mv-wan", "--prerelease", "-t", "Clip MV Tet lam bang Wan 2.2 (0 credit Flow)", "-n", "Khung Flow -> Wan 2.2 (Kaggle / HF ZeroGPU)")
_, j = sh("gh", "release", "view", "mv-wan", "--json", "assets"); da = {a["name"].rsplit(".", 1)[0] for a in json.loads(j)["assets"]}
sh("git", "fetch", "-q", "--depth", "1", "origin", "clip-mv"); _, l = sh("git", "ls-tree", "-r", "--name-only", "FETCH_HEAD")
khung = {os.path.basename(x).rsplit(".", 1)[0]: os.path.basename(x) for x in l.split() if x.startswith("khung/") and x.lower().endswith((".jpg", ".png"))}
veo = da_xong() | phim()
viec = chon(json.load(open(f"{D}/canh_mv.json", encoding="utf-8")), khung, veo, da)
sh("gh", "release", "download", "mv-wan", "-p", "trang_thai.json", "--clobber", ok=True)  # canh Kaggle dang giu (< 24 gio): bo qua
tt = json.load(open("trang_thai.json")) if os.path.exists("trang_thai.json") else {}
giu = set(tt.get("dang", [])) if not tt.get("lay") and time.time() - tt.get("day_luc", 0) < 86400 else set()
viec = [v for v in viec if v["id"] not in giu][:3]
print("canh san sang:", [v["id"] for v in viec]); os.makedirs("ra", exist_ok=True); loi = ""
c = None
for s in viec:
    try:
        im = Image.open(io.BytesIO(urllib.request.urlopen(s["url"], timeout=60).read())).convert("RGB"); W, H = 832, 480
        r = max(W / im.width, H / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
        a, t = (im.width - W) // 2, (im.height - H) // 2; im.crop((a, t, a + W, t + H)).save("in.png")
        c = c or Client(SP, token=os.environ["HF_TOKEN"]); ep = c.view_api(return_format="dict")["named_endpoints"]
        name = "/generate_video" if "/generate_video" in ep else list(ep)[0]; kw = {}
        for p in [x["parameter_name"] for x in ep[name]["parameters"]]:
            if "image" in p and "end" not in p and "last" not in p: kw[p] = handle_file("in.png")
            elif p in ("prompt", "input_prompt"): kw[p] = s["prompt"] + (DUOI.replace("festive Vietnamese Tet", "Vietnamese fishing village") if s["id"].startswith("GNN") else DUOI)
            elif "duration" in p: kw[p] = 5
        t0 = time.time()
        for lan in range(2):  # 26/12 Giam doc: het quota ma "Try again in" <= 30 phut -> cho roi thu lai 1 lan (repo public, phut Actions mien phi)
            try: res = c.predict(**kw, api_name=name); break
            except Exception as e2:
                m = re.search(r"Try again in (\d+):(\d+):(\d+)", str(e2)); cho = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) if m else 99999
                if lan or "quota" not in str(e2).lower() or cho > 1800: raise
                print("cho HF mo lai quota", cho, "s", flush=True); time.sleep(cho + 30); t0 = time.time()
        v = res[0] if isinstance(res, (list, tuple)) else res
        v = v.get("video", v) if isinstance(v, dict) else v; f = f"ra/{s['id']}.mp4"; shutil.copy(v, f); print("XONG", s["id"], round(time.time() - t0), "s", flush=True)
        sh("gh", "release", "upload", "mv-wan", f, "--clobber")
    except Exception as e:
        loi = repr(e)[:400]; print("LOI", s["id"], loi, flush=True)
        if "quota" in loi.lower(): print("HET QUOTA - luot sau lam tiep"); break
if viec and not os.listdir("ra") and "quota" not in loi.lower(): sys.exit("::error::HF khong ra clip (khong phai do het quota)")
