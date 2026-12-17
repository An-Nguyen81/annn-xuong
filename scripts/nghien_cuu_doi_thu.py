# Nghien cuu doi thu bang du lieu cong khai (chi DOC – GateGuard L0-L2; khong dang, khong sua kenh).
# 1) Mix Kids Music An gui: danh sach bang yt-dlp (flat) -> so lieu bang YouTube Data API (videos.list, channels.list).
# 2) Mau phim hai: YouTube Data API search.list theo tu khoa (order=viewCount) -> videos.list.
# 3) Am nhac (tuy chon): 60s audio dau -> BPM/tone bang librosa (neu yt-dlp tai duoc).
# Ket qua: MMO_INTELLIGENCE_HUB/01_COMPETITOR/data/*.json
import json, os, subprocess, sys, glob, re
from datetime import datetime, timezone
OUT = "ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/MMO_INTELLIGENCE_HUB/01_COMPETITOR/data"
os.makedirs(OUT, exist_ok=True)
MIX = os.environ.get("MIX", "https://www.youtube.com/watch?v=1ifVQ7CWCEs&list=RD1ifVQ7CWCEs&start_radio=1")
SO_MIX = int(os.environ.get("SO_MIX", "50"))
COMEDY_Q = [
    "silent comedy animation", "funny animated short film no dialogue", "slapstick cartoon short",
    "3d animated short film funny", "funny animation shorts", "cartoon comedy compilation for kids and family",
    "animated short film comedy award winning", "funny 3d cartoon short #shorts",
]
NGAY = datetime.now(timezone.utc).strftime("%F %T UTC")


def ytdlp(*a):
    r = subprocess.run(["yt-dlp", "--no-warnings", "--ignore-errors", *a], capture_output=True, text=True, timeout=1800)
    js = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]
    if not js: print("LOI yt-dlp rc", r.returncode, " ".join(a)[:120], "| out:", r.stdout[:200], "| err:", r.stderr[-500:], flush=True)
    return js


def api():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    tok = (os.environ.get("YT_REFRESH_TOKEN") or os.environ.get("YT_REFRESH_TOKEN_PHIM") or "").strip()
    cr = Credentials(None, refresh_token=tok, client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                     token_uri="https://oauth2.googleapis.com/token")
    return build("youtube", "v3", credentials=cr, cache_discovery=False)


def giay(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


def chi_tiet(yt, ids):
    vs, ch = [], {}
    for i in range(0, len(ids), 50):
        vs += yt.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids[i:i + 50])).execute().get("items", [])
    cids = list({v["snippet"]["channelId"] for v in vs})
    for i in range(0, len(cids), 50):
        for c in yt.channels().list(part="statistics,snippet", id=",".join(cids[i:i + 50])).execute().get("items", []):
            ch[c["id"]] = {"sub": int(c["statistics"].get("subscriberCount", 0)), "view": int(c["statistics"].get("viewCount", 0)),
                           "video": int(c["statistics"].get("videoCount", 0)), "tao": c["snippet"].get("publishedAt", "")[:10],
                           "nuoc": c["snippet"].get("country")}
    out = []
    for v in vs:
        sn, st = v["snippet"], v.get("statistics", {})
        th = sn.get("thumbnails", {})
        out.append({"id": v["id"], "title": sn["title"], "channel": sn["channelTitle"], "channel_id": sn["channelId"],
                    "kenh": ch.get(sn["channelId"], {}), "dang": sn["publishedAt"][:10],
                    "view": int(st.get("viewCount", 0)), "like": int(st.get("likeCount", 0)), "comment": int(st.get("commentCount", 0)),
                    "giay": giay(v["contentDetails"].get("duration")), "made_for_kids": v.get("status", {}).get("madeForKids"),
                    "ngon_ngu": sn.get("defaultAudioLanguage") or sn.get("defaultLanguage"), "tags": (sn.get("tags") or [])[:25],
                    "mo_ta_dau": (sn.get("description") or "")[:400],
                    "thumb": (th.get("maxres") or th.get("high") or th.get("default") or {}).get("url")})
    return out


yt = api()
# ---------- 1. MIX KIDS MUSIC ----------
flat_raw = ytdlp("--flat-playlist", "-j", "--playlist-end", str(SO_MIX), MIX)
json.dump([{k: l.get(k) for k in ("id", "title", "channel", "duration")} for l in flat_raw],
          open(f"{OUT}/kids_mix_flat.json", "w"), ensure_ascii=False, indent=1)
ids = [i for i in dict.fromkeys([l.get("id") for l in flat_raw] + os.environ.get("THEM_ID", "").split(",")) if i]  # mix la radio, moi lan 1 khac -> gop them id lan truoc
mix = chi_tiet(yt, ids) if ids else []
thu_tu = {i: n for n, i in enumerate(ids)}; mix.sort(key=lambda x: thu_tu.get(x["id"], 999))
print("MIX", len(ids), "id ->", len(mix), "co so lieu", flush=True)

# ---------- 2. AM NHAC (tuy chon) ----------
try:
    import librosa, numpy as np
    for x in mix[: int(os.environ.get("SO_AUDIO", "25"))]:
        f = f"/tmp/a_{x['id']}"
        subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "bestaudio", "-x", "--audio-format", "wav",
                        "--download-sections", "*0-60", "-o", f + ".%(ext)s", f"https://www.youtube.com/watch?v={x['id']}"],
                       timeout=300, capture_output=True)
        w = glob.glob(f + "*.wav")
        if not w: print("khong tai duoc audio", x["id"], flush=True); continue
        y, sr = librosa.load(w[0], sr=22050, mono=True)
        tempo = float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=sr)[0])[0])
        chroma = librosa.feature.chroma_cqt(y=y, sr=sr).mean(axis=1)
        x["am"] = {"bpm": round(tempo, 1), "tone_manh": "C C# D D# E F F# G G# A A# B".split()[int(chroma.argmax())],
                   "do_sang_hz": round(float(librosa.feature.spectral_centroid(y=y, sr=sr).mean()))}
        print("AM", x["id"], x["am"], flush=True)
except Exception as e:
    print("bo qua phan am nhac", repr(e)[:200])
json.dump({"nguon": MIX, "ngay": NGAY, "videos": mix}, open(f"{OUT}/kids_mix_{ids[0] if ids else 'x'}.json", "w"), ensure_ascii=False, indent=1)

# ---------- 3. COMEDY (search.list 100 don vi quota/lan) ----------
seen, cand = set(), []
for q in COMEDY_Q:
    for dur in ("short", "medium"):
        try:
            r = yt.search().list(part="id", q=q, type="video", order="viewCount", videoDuration=dur, maxResults=25).execute()
        except Exception as e:
            print("LOI search", q, repr(e)[:200]); continue
        for it in r.get("items", []):
            i = it["id"]["videoId"]
            if i not in seen: seen.add(i); cand.append(i)
top = chi_tiet(yt, cand) if cand else []
top.sort(key=lambda v: v["view"], reverse=True)
json.dump({"ngay": NGAY, "tu_khoa": COMEDY_Q, "ung_vien": len(cand), "videos": top}, open(f"{OUT}/comedy_mau.json", "w"), ensure_ascii=False, indent=1)
print("XONG mix", len(mix), "comedy", len(top))
if not mix and not top: sys.exit(1)
