#!/usr/bin/env python3
"""DO cong cu AI mien phi: HF Space nao dang song, tham so gi; Kaggle co GPU nao chay duoc. KHONG ton luot GPU HF."""
import json, os, subprocess, sys, tempfile, urllib.parse, urllib.request

def get(u):
    r = urllib.request.Request(u, headers={"Authorization": "Bearer " + os.environ["HF_TOKEN"].strip()})
    return json.load(urllib.request.urlopen(r, timeout=40))

def hf():
    from gradio_client import Client
    for q in sys.argv[2:] or ["LTX-2.5", "LTX-2.3", "FLUX.2 klein", "Qwen-Image-Edit-2511", "Kandinsky 6", "wan2-2 fast", "HunyuanVideo 1.5"]:
        print("\n######", q)
        ds = get("https://huggingface.co/api/spaces?" + urllib.parse.urlencode({"search": q, "sort": "likes", "direction": -1, "limit": 8}))
        n = 0
        for s in ds:
            try:
                i = get("https://huggingface.co/api/spaces/" + s["id"]); rt = i.get("runtime", {}); hw = (rt.get("hardware") or {}).get("current")
                print("-", s["id"], "| tim", s.get("likes"), "|", rt.get("stage"), "|", hw, "| models", (i.get("models") or [])[:3])
                if rt.get("stage") == "RUNNING" and n < 2:
                    n += 1; ep = Client(s["id"], token=os.environ["HF_TOKEN"].strip(), verbose=False).view_api(return_format="dict", print_info=False)["named_endpoints"]
                    for k, v in list(ep.items())[:8]:
                        print("    ", k, [(p["parameter_name"], str(p.get("python_type", {}).get("type"))[:28], str(p.get("parameter_default"))[:28]) for p in v["parameters"]][:16])
            except Exception as e: print("    loi", s["id"], repr(e)[:160])

def kaggle():
    """2 kernel do rieng (khong dung kernel ganuna-mv-wan): P100 va T4, moi cai vai chuc giay."""
    u = os.environ["KAGGLE_USERNAME"].strip()
    def sh(*a):
        r = subprocess.run(a, capture_output=True, text=True); return (r.stdout + r.stderr).replace(u, "***")
    for g, t in (("NvidiaTeslaP100", "p100"), ("NvidiaTeslaT4", "t4")):
        kn = f"{u}/annn-do-gpu-{t}"; o = sh("kaggle", "kernels", "status", kn); print("==", t, o.strip()[-200:])
        if "has status" in o:
            if any(x in o.lower() for x in ("complete", "status \"kernelworkerstatus.error")):
                d = tempfile.mkdtemp(); sh("kaggle", "kernels", "output", kn, "-p", d)
                for f in os.listdir(d): print(f, open(os.path.join(d, f), errors="ignore").read()[-1500:].replace(u, "***"))
            continue
        d = tempfile.mkdtemp()
        open(d + "/chay.py", "w").write("import subprocess,torch\nprint(subprocess.run(['nvidia-smi','-L'],capture_output=True,text=True).stdout)\nprint('torch',torch.__version__,torch.cuda.is_available())\nx=torch.ones(1000,1000,device='cuda');print('TINH OK',float((x@x).sum()))\n")
        json.dump({"id": kn, "title": f"annn-do-gpu-{t}", "code_file": "chay.py", "language": "python", "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
                   "machine_shape": g, "dataset_sources": [], "competition_sources": [], "kernel_sources": []}, open(d + "/kernel-metadata.json", "w"))
        print(sh("kaggle", "kernels", "push", "-p", d)[-300:])
    print("mv-wan:", sh("kaggle", "kernels", "status", f"{u}/ganuna-mv-wan").strip()[-200:])
    print("quota:", sh("kaggle", "quota")[-500:])

{"hf": hf, "kaggle": kaggle}[sys.argv[1]]()
