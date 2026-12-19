#!/usr/bin/env python3
"""Agnes Video 2.5 Flash (API mien phi): anh khung -> clip 720p 16:9. Chi dung model '-flash' (model khong flash la tra phi).
Dung: python3 agnes_free.py <url_anh_cong_khai> <giay 4|5|6|8|10|12> <ten_file> <prompt>   |   python3 agnes_free.py --tu-kiem
Can bien AGNES_API_KEY. Hang doi day (503) thi tu thu lai trong 15 phut; khong xoay key, khong lach han muc."""
import json, os, re, sys, time, urllib.error, urllib.request
G = "https://apihub.agnes-ai.com/v1/videos"; MODEL = "agnes-video-2.5-flash"
def than(url, giay, prompt):
    if not url.startswith("https://"): sys.exit("LOI: anh phai la URL https cong khai")
    if giay not in (4, 5, 6, 8, 10, 12): sys.exit("LOI: giay phai la 4, 5, 6, 8, 10 hoac 12")
    return {"model": MODEL, "prompt": prompt, "mode": "keyframe", "first_frame": url, "seconds": str(giay), "size": "720P", "aspect_ratio": "16:9", "seed": 42}
def goi(url, data=None):
    r = urllib.request.Request(url, json.dumps(data).encode() if data else None, {"Authorization": "Bearer " + os.environ["AGNES_API_KEY"].strip(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=90) as h: return h.status, json.load(h)
    except urllib.error.HTTPError as e:
        t = e.read().decode(errors="ignore")
        try: return e.code, json.loads(t)
        except ValueError: return e.code, {"message": t[:200]}
def link(d):
    for x in (d, d.get("data") or {}, d.get("metadata") or {}):
        if isinstance(x, dict) and (x.get("video_url") or x.get("url")): return x.get("video_url") or x.get("url")
def main(url, giay, ten, prompt):
    if not re.fullmatch(r"[\w-]+", ten): sys.exit("LOI: ten file chi gom chu, so, _ va -")
    t0 = time.time(); p = than(url, int(giay), prompt)
    while True:
        ma, d = goi(G, p)
        if ma < 300: break
        if ma not in (429, 503) or time.time() - t0 > 900: sys.exit(f"LOI gui viec: HTTP {ma} {json.dumps(d, ensure_ascii=False)[:300]}")
        print("hang doi day, cho 60 giay", ma, flush=True); time.sleep(60)
    i = d.get("video_id") or d.get("task_id") or d.get("id"); print("da nhan viec", flush=True); loi = 0
    while time.time() - t0 < 2700:
        time.sleep(20); ma, d = goi(f"{G}/{i}"); s = str(d.get("status", "")).lower()
        if s == "completed":
            os.makedirs("ra", exist_ok=True); urllib.request.urlretrieve(link(d), f"ra/{ten}.mp4")
            print(json.dumps({"ok": True, "tep": f"ra/{ten}.mp4", "giay_tao": round(time.time() - t0), "byte": os.path.getsize(f"ra/{ten}.mp4")})); return
        if s == "failed": sys.exit("LOI tao clip: " + json.dumps(d.get("error"), ensure_ascii=False)[:300])
        loi = loi + 1 if ma >= 400 else 0
        if loi > 8: sys.exit(f"LOI hoi ket qua: HTTP {ma}")
    sys.exit("LOI: qua 45 phut chua xong")
if __name__ == "__main__":
    if "--tu-kiem" in sys.argv:
        b = than("https://a/b.png", 8, "x"); assert b["model"].endswith("-flash") and b["seconds"] == "8" and b["mode"] == "keyframe"
        assert link({"metadata": {"url": "u"}}) == "u" and link({"data": {"video_url": "v"}}) == "v" and link({}) is None; print("OK")
    else: main(*sys.argv[1:5])
