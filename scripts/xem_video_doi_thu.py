# Xem va nghe video doi thu bang Gemini (free tier) -> phan tich hook/nhac/hinh/thumbnail co cau truc.
# Doc: MMO_INTELLIGENCE_HUB/01_COMPETITOR/data/kids_mix_*.json, comedy_mau.json (do nghien_cuu_doi_thu.py tao)
# Ghi: data/xem_kids.json, data/xem_comedy.json. Chi DOC du lieu cong khai, toi da SO_VIDEO video/nhom (chan dot quota).
import json, os, re, glob, time, base64, urllib.request
D = "ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/MMO_INTELLIGENCE_HUB/01_COMPETITOR/data"
KEY = os.environ["GEMINI_API_KEY"].strip()
API = "https://generativelanguage.googleapis.com"
MODELS = ["gemini-2.5-flash", "gemini-3.5-flash-lite", "gemini-3.8-flash"]
N = int(os.environ.get("SO_VIDEO", "12"))
S = {"type": "OBJECT", "properties": {
    "hook_0_3s": {"type": "STRING"}, "hook_3_10s": {"type": "STRING"}, "nhan_vat_xuat_hien_giay": {"type": "NUMBER"},
    "tinh_huong_mo_dau": {"type": "STRING"}, "muc_tieu_nhan_vat": {"type": "STRING"}, "xung_dot": {"type": "STRING"},
    "cach_gay_cuoi_hoac_cuon": {"type": "STRING"}, "cao_trao": {"type": "STRING"}, "twist": {"type": "STRING"},
    "ket_thuc": {"type": "STRING"}, "nhip_dung_giay_moi_canh": {"type": "NUMBER"}, "camera": {"type": "STRING"},
    "lip_sync": {"type": "STRING"}, "co_loi_thoai": {"type": "BOOLEAN"},
    "nhac_tempo_bpm_uoc": {"type": "NUMBER"}, "nhac_cau_truc": {"type": "STRING"}, "nhac_hook": {"type": "STRING"},
    "nhac_nhac_cu": {"type": "STRING"}, "nhac_giong": {"type": "STRING"}, "so_lan_lap_dieu_khuc": {"type": "NUMBER"},
    "thumb_mo_ta": {"type": "STRING"}, "thumb_mau_chu_dao": {"type": "STRING"}, "thumb_chu": {"type": "STRING"},
    "thumb_bieu_cam": {"type": "STRING"}, "thumb_bo_cuc": {"type": "STRING"},
    "chat_luong_3d": {"type": "STRING"}, "dau_hieu_ai": {"type": "STRING"},
    "bai_hoc": {"type": "STRING"}, "khong_duoc_chep": {"type": "STRING"}},
    "required": ["hook_0_3s", "hook_3_10s", "tinh_huong_mo_dau", "cach_gay_cuoi_hoac_cuon", "ket_thuc", "bai_hoc", "thumb_mo_ta"]}
HD = """Bạn là chuyên gia phân tích nội dung YouTube (nhạc thiếu nhi / phim hoạt hình hài). Xem và NGHE video đính kèm (chỉ phần đầu) và ảnh thumbnail.
Trả lời tiếng Việt, cụ thể, mô tả đúng cái thấy/nghe được, có mốc giây. Không đoán số liệu hiệu suất. Trường nào không áp dụng ghi "không có".
nhac_*: chỉ điền nếu có nhạc. bai_hoc: 2-3 nguyên lý có thể học (không chép nhân vật/cốt truyện). khong_duoc_chep: yếu tố thuộc IP riêng của họ."""


def http(url, body):
    rq = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": KEY})
    try:
        return json.loads(urllib.request.urlopen(rq, timeout=600).read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} {e.read()[:300]}")


def goi(parts):
    body = {"contents": [{"role": "user", "parts": parts}],
            "generationConfig": {"responseMimeType": "application/json", "responseSchema": S, "temperature": 0.3,
                                 "maxOutputTokens": 8192, "mediaResolution": "MEDIA_RESOLUTION_LOW"}}
    loi = None
    for m in MODELS:
        for lan in range(2):
            try:
                j = http(f"{API}/v1beta/models/{m}:generateContent", body)
                txt = "".join(p.get("text", "") for p in (j.get("candidates") or [{}])[0].get("content", {}).get("parts", []))
                return m, json.loads(txt)
            except Exception as e:
                loi = e; print("loi", m, str(e)[:200], flush=True)
                if "429" in str(e) or "404" in str(e): break
                time.sleep(15)
    raise RuntimeError(loi)


def xem(nhom, vs):
    out = []
    f0 = f"{D}/xem_{nhom}.json"
    da = {x["id"] for x in json.load(open(f0))} if os.path.exists(f0) else set()
    vs = [v for v in vs if v["id"] not in da]  # chi xem video chua phan tich
    for v in vs[:N]:
        parts = [{"file_data": {"file_uri": f"https://www.youtube.com/watch?v={v['id']}"},
                  "video_metadata": {"end_offset": "90s"}}]
        try:
            img = urllib.request.urlopen(f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg", timeout=30).read()
            parts.append({"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(img).decode()}})
        except Exception as e:
            print("khong lay thumbnail", v["id"], e)
        ctx = f"Tiêu đề: {v['title']}\nKênh: {v['channel']}\nĐộ dài: {v['giay']}s\nNhóm: {nhom}"
        try:
            m, r = goi(parts + [{"text": HD + "\n\n" + ctx}])
            out.append({"id": v["id"], "title": v["title"], "channel": v["channel"], "view": v["view"], "giay": v["giay"],
                        "dang": v["dang"], "model": m, "phan_tich": r}); print("OK", nhom, v["id"], flush=True)
        except Exception as e:
            print("BO", v["id"], str(e)[:200], flush=True)
        time.sleep(8)
    f = f"{D}/xem_{nhom}.json"
    cu = json.load(open(f)) if os.path.exists(f) else []
    moi = {x["id"] for x in out}
    json.dump([x for x in cu if x["id"] not in moi] + out, open(f, "w"), ensure_ascii=False, indent=1)
    return out


kids = []
for f in glob.glob(f"{D}/kids_mix_*.json"):
    if "flat" in f: continue
    kids += json.load(open(f))["videos"]
# uu tien bai moi thang lon (view/ngay) + du bai tieng Viet
from datetime import date
for v in kids: v["vpd"] = v["view"] / max(1, (date.today() - date.fromisoformat(v["dang"])).days)
moi = sorted([v for v in kids if v["dang"] >= "2026-01-01"], key=lambda v: -v["vpd"])
vi = sorted([v for v in kids if (v.get("ngon_ngu") or "").startswith("vi")], key=lambda v: -v["vpd"])
chon, seen = [], set()
for v in [x for pair in zip(moi, vi) for x in pair]:
    if v["id"] not in seen: seen.add(v["id"]); chon.append(v)
if os.environ.get("NHOM", "ca_hai") in ("ca_hai", "kids"): xem("kids", chon)

bad = re.compile(r"rhyme|song|hulk|spider|mario|squid|peppa|luffy|onepiece|pubg|bgmi|quokka|burj|trypo|ghulam|bhoot|ishowspeed|inside out|let it go|diwali|bheem|special effects|vfx|tobacco|horror|aloo|unicorn|como|curious|natural habitat|ai animation|desi|indian|kpop", re.I)
com = [v for v in json.load(open(f"{D}/comedy_mau.json"))["videos"] if v["view"] > 0 and not bad.search(v["title"] + " " + v["channel"])]
# tron theo do dai: ngan (<=60s) va dai (>60s), uu tien moi 2024+
ngan = [v for v in com if v["giay"] <= 60]; dai = [v for v in com if v["giay"] > 60]
chon = [x for pair in zip(ngan, dai) for x in pair]
if os.environ.get("NHOM", "ca_hai") in ("ca_hai", "comedy"): xem("comedy", chon)
