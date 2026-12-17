# Nghien cuu doi thu bang du lieu cong khai (yt-dlp, khong dang nhap, khong dang bai).
# 1) Playlist/mix Kids Music An gui -> metadata tung video + BPM/giong (librosa, 60s audio dau).
# 2) Mau phim hai khong loi -> metadata top video theo nhieu tu khoa.
# Ket qua: MMO_INTELLIGENCE_HUB/01_COMPETITOR/data/*.json
import json, os, subprocess, sys, glob, statistics
OUT = "ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/MMO_INTELLIGENCE_HUB/01_COMPETITOR/data"
os.makedirs(OUT, exist_ok=True)
MIX = os.environ.get("MIX", "https://www.youtube.com/watch?v=1ifVQ7CWCEs&list=RD1ifVQ7CWCEs&start_radio=1")
SO_MIX = int(os.environ.get("SO_MIX", "50"))
COMEDY_Q = [
    "silent comedy animation short", "funny 3d animation short film no dialogue", "cartoon slapstick short animated",
    "pixar style funny short film", "animated comedy shorts compilation", "funny animation shorts viral",
    "oggy cockroaches style comedy", "3d animated short film funny award",
]
KEYS = ["id", "title", "channel", "channel_id", "channel_follower_count", "view_count", "like_count", "comment_count",
        "upload_date", "duration", "categories", "tags", "language", "thumbnail", "chapters"]


def ytdlp(*a):
    r = subprocess.run(["yt-dlp", "--no-warnings", "--ignore-errors", *a], capture_output=True, text=True, timeout=1800)
    if not r.stdout.strip(): print("LOI yt-dlp rc", r.returncode, " ".join(a)[:120], r.stderr[-600:], flush=True)
    return [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]


def chi_tiet(ids):
    out = []
    for i in ids:
        d = ytdlp("-J", "--skip-download", f"https://www.youtube.com/watch?v={i}")
        if not d: continue
        d = d[0]; x = {k: d.get(k) for k in KEYS}
        x["description_head"] = (d.get("description") or "")[:500]
        x["tags"] = (x.get("tags") or [])[:25]
        x["chapters"] = [c.get("title") for c in (d.get("chapters") or [])][:30]
        out.append(x); print("OK", i, x["view_count"], (x["title"] or "")[:60], flush=True)
    return out


# ---------- 1. MIX KIDS MUSIC ----------
flat = []
flat_raw = ytdlp("--flat-playlist", "-j", "--playlist-end", str(SO_MIX), MIX)
for l in flat_raw:
    flat.append(l.get("id"))
json.dump([{k: l.get(k) for k in ("id", "title", "channel", "view_count", "duration")} for l in flat_raw], open(f"{OUT}/kids_mix_flat.json", "w"), ensure_ascii=False, indent=1)
flat = [i for i in dict.fromkeys(flat) if i]
print("MIX co", len(flat), "video", flush=True)
mix = chi_tiet(flat)
# am nhac: 60s audio dau -> tempo, cao do trung binh, do sang
try:
    import librosa, numpy as np
    for x in mix[: int(os.environ.get("SO_AUDIO", "25"))]:
        f = f"/tmp/a_{x['id']}"
        subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "bestaudio", "-x", "--audio-format", "wav",
                        "--download-sections", "*0-60", "-o", f + ".%(ext)s", f"https://www.youtube.com/watch?v={x['id']}"], timeout=300)
        w = glob.glob(f + "*.wav")
        if not w: continue
        y, sr = librosa.load(w[0], sr=22050, mono=True)
        tempo = float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=sr)[0])[0])
        chroma = librosa.feature.chroma_cqt(y=y, sr=sr).mean(axis=1)
        x["am"] = {"bpm": round(tempo, 1), "tone_manh": "C C# D D# E F F# G G# A A# B".split()[int(chroma.argmax())],
                   "do_sang_hz": round(float(librosa.feature.spectral_centroid(y=y, sr=sr).mean())),
                   "nang_luong_rms": round(float(librosa.feature.rms(y=y).mean()), 4)}
        print("AM", x["id"], x["am"], flush=True)
except Exception as e:
    print("bo qua phan am nhac", repr(e)[:200])
json.dump({"nguon": MIX, "ngay": subprocess.run(["date", "-u", "+%F %T"], capture_output=True, text=True).stdout.strip(),
           "videos": mix}, open(f"{OUT}/kids_mix_{flat[0] if flat else 'x'}.json", "w"), ensure_ascii=False, indent=1)

# ---------- 2. COMEDY ----------
seen, com = set(), []
for q in COMEDY_Q:
    for l in ytdlp("--flat-playlist", "-j", f"ytsearch15:{q}"):
        i = l.get("id")
        if i and i not in seen: seen.add(i); com.append({"id": i, "q": q, "title": l.get("title"), "channel": l.get("channel"),
                                                         "view_count": l.get("view_count"), "duration": l.get("duration")})
com.sort(key=lambda v: v.get("view_count") or 0, reverse=True)
top = chi_tiet([v["id"] for v in com[: int(os.environ.get("SO_COMEDY", "60"))]])
json.dump({"tu_khoa": COMEDY_Q, "ung_vien": len(com), "videos": top}, open(f"{OUT}/comedy_mau.json", "w"), ensure_ascii=False, indent=1)
print("XONG mix", len(mix), "comedy", len(top))
if not mix and not top and not flat_raw: sys.exit(1)
