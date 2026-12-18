# SĂN VIDEO VIRAL (An yêu cầu 17/12/2026: agent tìm kiếm phải làm việc thật).
# Không dùng Gemini/Claude: chỉ YouTube Data API (OAuth sẵn có, quota miễn phí) -> số liệu THẬT.
# Tìm video đăng trong N ngày gần đây theo từ khoá 3 mảng (nhạc thiếu nhi VN, phim hoạt hình hài, kỹ năng an toàn),
# xếp hạng theo "vượt kênh" = view / số người đăng ký (video nhỏ mà nổ như "Alo Biệt Đội Cứu Hộ" 27,8 triệu view / kênh 15,6K sub).
# Ra: MMO_INTELLIGENCE_HUB/02_VIRAL/<ngày>.md + .json, Telegram top 6. Giám đốc MMO đọc file này để phân tích & áp dụng.
import os, json, re, datetime as dt, urllib.request, urllib.parse
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

NGAY = dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).strftime('%Y-%m-%d')
SO_NGAY = int(os.environ.get('SO_NGAY', '90'))
OUT = 'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/MMO_INTELLIGENCE_HUB/02_VIRAL'
TU_KHOA = {
  'nhac_thieu_nhi': ['nhạc thiếu nhi', 'nhạc thiếu nhi hoạt hình', 'bài hát thiếu nhi vui nhộn', 'nhạc thiếu nhi tết', 'nhạc cho bé', 'bé học hát'],
  'ky_nang_an_toan': ['kỹ năng an toàn cho bé', 'bé học kỹ năng', 'nhạc thiếu nhi kỹ năng', 'phim hoạt hình an toàn trẻ em'],
  'phim_hai': ['phim hoạt hình hài', 'hoạt hình hài hước', 'phim hoạt hình vui nhộn', 'hoạt hình 3d hài'],
}
def api():
    tok = os.environ.get('YT_REFRESH_TOKEN') or os.environ.get('YT_REFRESH_TOKEN_PHIM')
    cr = Credentials(None, refresh_token=tok, client_id=os.environ['YT_CLIENT_ID'], client_secret=os.environ['YT_CLIENT_SECRET'],
                     token_uri='https://oauth2.googleapis.com/token')
    return build('youtube', 'v3', credentials=cr, cache_discovery=False)
def giay(iso):
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', iso or '')
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0

yt = api()
# CHE DO CHI TIET (18/12/2026): CHI_TIET="id1,id2" hoac "top8" -> mo ta day du (thuong co loi bai hat), tag, like, kenh -> 02_VIRAL/chi_tiet/<id>.json.
# 1 don vi quota/50 video (san day du = 1.400), khong gui Telegram. De Giam doc MMO viet bai hoc tu du lieu that.
ct = os.environ.get('CHI_TIET', '').strip()
if ct:
    if re.fullmatch(r'top\d+', ct):
        moi = sorted(f for f in os.listdir(OUT) if re.fullmatch(r'\d{4}-\d\d-\d\d\.json', f))[-1]
        L = [x['id'] for x in json.load(open(f'{OUT}/{moi}', encoding='utf-8'))][:min(50, int(ct[3:]))]
    else: L = [x.strip() for x in ct.split(',') if x.strip()][:50]
    os.makedirs(f'{OUT}/chi_tiet', exist_ok=True)
    vs = yt.videos().list(part='snippet,statistics,contentDetails,status', id=','.join(L)).execute().get('items', [])
    kenh = {c['id']: c for c in yt.channels().list(part='snippet,statistics', id=','.join({v['snippet']['channelId'] for v in vs})).execute().get('items', [])} if vs else {}
    for v in vs:
        s, st, k = v['snippet'], v['statistics'], kenh.get(v['snippet']['channelId'], {})
        json.dump(dict(id=v['id'], lay_ngay=NGAY, tieu_de=s['title'], mo_ta=s.get('description', ''), tags=s.get('tags', []), dang=s['publishedAt'], giay=giay(v['contentDetails']['duration']),
                       view=int(st.get('viewCount', 0)), like=int(st.get('likeCount', 0)), madeForKids=v.get('status', {}).get('madeForKids'), kenh=s['channelTitle'],
                       kenh_sub=int(k.get('statistics', {}).get('subscriberCount', 0) or 0), kenh_so_video=int(k.get('statistics', {}).get('videoCount', 0) or 0),
                       kenh_tong_view=int(k.get('statistics', {}).get('viewCount', 0) or 0), kenh_tao=k.get('snippet', {}).get('publishedAt', '')),
                  open(f"{OUT}/chi_tiet/{v['id']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('CHI TIET', v['id'], s['title'][:60], '| mo ta', len(s.get('description', '')), 'ky tu')
    raise SystemExit(0 if vs else 'LOI: khong lay duoc video nao')
sau = (dt.datetime.utcnow() - dt.timedelta(days=SO_NGAY)).strftime('%Y-%m-%dT00:00:00Z')
ids = {}
for mang, ds in TU_KHOA.items():
    for q in ds:
        r = yt.search().list(part='id', q=q, type='video', order='viewCount', publishedAfter=sau,
                             regionCode='VN', relevanceLanguage='vi', maxResults=25).execute()
        for it in r.get('items', []): ids.setdefault(it['id']['videoId'], mang)
vs = []
L = list(ids)
for i in range(0, len(L), 50):
    vs += yt.videos().list(part='snippet,statistics,contentDetails', id=','.join(L[i:i+50])).execute().get('items', [])
cids = list({v['snippet']['channelId'] for v in vs}); subs = {}
for i in range(0, len(cids), 50):
    for c in yt.channels().list(part='statistics', id=','.join(cids[i:i+50])).execute().get('items', []):
        subs[c['id']] = int(c['statistics'].get('subscriberCount', 0) or 0)
hom_nay = dt.datetime.utcnow()
kq = []
for v in vs:
    s, st = v['snippet'], v['statistics']; view = int(st.get('viewCount', 0)); sub = subs.get(s['channelId'], 0)
    ngay = max(1, (hom_nay - dt.datetime.strptime(s['publishedAt'][:10], '%Y-%m-%d')).days)
    kq.append(dict(id=v['id'], mang=ids[v['id']], tieu_de=s['title'], kenh=s['channelTitle'], view=view, sub=sub,
                   vuot_kenh=round(view / max(sub, 1000), 1), view_ngay=view // ngay, ngay=ngay,
                   giay=giay(v['contentDetails']['duration']), dang=s['publishedAt'][:10], url=f"https://youtu.be/{v['id']}"))
kq = [x for x in kq if x['view'] >= 100_000]
kq.sort(key=lambda x: (x['vuot_kenh'], x['view_ngay']), reverse=True)
os.makedirs(OUT, exist_ok=True)
json.dump(kq, open(f'{OUT}/{NGAY}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def dong(x): return f"| {x['mang']} | [{x['tieu_de'][:70]}]({x['url']}) | {x['kenh']} | {x['view']:,} | {x['sub']:,} | {x['vuot_kenh']}× | {x['view_ngay']:,} | {x['giay']//60}:{x['giay']%60:02d} | {x['dang']} |"
md = [f'# Săn video viral {NGAY} (YouTube API, số liệu thật, {SO_NGAY} ngày gần đây, VN)', '',
      f'Quét {len(ids)} video từ {sum(len(d) for d in TU_KHOA.values())} từ khoá; giữ {len(kq)} video ≥ 100K view. "Vượt kênh" = view ÷ sub (≥ 1000).',
      'Giám đốc MMO: xem top 5 mỗi mảng (tải bằng yt-dlp nếu cần), ghi bài học vào HOC_LINK của kênh tương ứng, áp dụng vào bài/tập kế tiếp.', '',
      '| Mảng | Video | Kênh | View | Sub | Vượt kênh | View/ngày | Dài | Đăng |', '|---|---|---|---|---|---|---|---|---|']
for mang in TU_KHOA:
    md += [dong(x) for x in [y for y in kq if y['mang'] == mang][:15]]
open(f'{OUT}/{NGAY}.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print('\n'.join(md[:30]))
tok, chat = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip(), os.environ.get('TELEGRAM_CHAT_ID', '').strip()
if tok and chat and kq:
    msg = f'🔎 Săn viral {NGAY}: {len(kq)} video ≥100K view ({SO_NGAY} ngày). Top vượt kênh:\n' + '\n'.join(
        f"• {x['tieu_de'][:55]} – {x['view']/1e6:.1f}tr view / kênh {x['sub']/1e3:.0f}K sub ({x['vuot_kenh']}×) {x['url']}" for x in kq[:6])
    urllib.request.urlopen(f'https://api.telegram.org/bot{tok}/sendMessage', data=urllib.parse.urlencode(
        {'chat_id': chat, 'text': msg, 'disable_web_page_preview': 'true'}).encode(), timeout=30)
