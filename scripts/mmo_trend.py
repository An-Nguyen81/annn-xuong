#!/usr/bin/env python3
"""MMO TREND (thay tac vu Gemini CLI bi treo 150 phut, 3/3 lan that bai 9-14/12/2026).
Goi thang Gemini API co Google Search (grounding), co gioi han thoi gian, luon bao Telegram.
2 kenh: (1) Nhac thieu nhi "Ga Nu Na" tieng Viet, ca si be Na & Ga 3D; (2) Phim hoat hinh hai 3D GaNuNa (Na & Ga).
Ra: $M/IDEAS/trend-<ngay>.md, $M/IDEAS/sang-tao-<ngay>.md, bao-cao/mmo-sang/<ngay>.md (Telegram).
Bien: GEMINI_API_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID.
"""
import json, os, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta

VN = timezone(timedelta(hours=7))
NGAY = datetime.now(VN).strftime('%Y-%m-%d')
M = 'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING'
KEY = os.environ.get('GEMINI_API_KEY', '').strip()
TOK = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
CHAT = os.environ.get('TELEGRAM_CHAT_ID', '').strip()
MODELS = [m for m in [os.environ.get('GEMINI_MODEL_TREND'), 'gemini-3.5-flash-lite', 'gemini-3.8-flash', 'gemini-2.5-flash'] if m]
API = 'https://generativelanguage.googleapis.com/v1beta/models'


def an(s):
    s = str(s)
    for k in (KEY, TOK):
        if k:
            s = s.replace(k, '***')
    return s


def post(url, body, headers=None, timeout=240):
    h = {'Content-Type': 'application/json'}
    h.update(headers or {})
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'HTTP {e.code}: {an(e.read()[:900].decode("utf-8", "ignore"))}') from None


def tg(txt):
    if not TOK or not CHAT:
        print('(khong co telegram)', txt); return
    for i in range(0, min(len(txt), 11700), 3900):
        try:
            post(f'https://api.telegram.org/bot{TOK}/sendMessage',
                 {'chat_id': CHAT, 'text': txt[i:i + 3900], 'disable_web_page_preview': True}, timeout=30)
        except Exception as e:
            print('tg loi', an(e))


class HetTimKiem(Exception):
    pass


def gemini(prompt, search=True):
    body = {'contents': [{'role': 'user', 'parts': [{'text': prompt}]}],
            'generationConfig': {'temperature': 0.5, 'maxOutputTokens': 8192}}
    if search:
        body['tools'] = [{'google_search': {}}]
    loi = None
    for m in MODELS:
        for lan in range(2):
            try:
                j = post(f'{API}/{m}:generateContent', body, headers={'x-goog-api-key': KEY})
                c = (j.get('candidates') or [{}])[0]
                txt = ''.join(p.get('text', '') for p in (c.get('content') or {}).get('parts', []))
                if not txt.strip():
                    raise RuntimeError('tra rong: ' + str(c.get('finishReason')))
                nguon = []
                for ch in (c.get('groundingMetadata') or {}).get('groundingChunks', []) or []:
                    w = ch.get('web') or {}
                    if w.get('uri') and (w.get('title'), w['uri']) not in nguon:
                        nguon.append((w.get('title') or w['uri'], w['uri']))
                print(f'gemini {m} ok, {len(txt)} ky tu, {len(nguon)} nguon')
                return txt.strip(), nguon
            except Exception as e:
                loi = e
                print(f'gemini {m} lan {lan + 1} loi:', an(e))
                time.sleep(15)
                if 'HTTP 429' in str(e) and 'PerDay' in str(e):
                    break
    if search:
        raise HetTimKiem(an(loi))
    raise RuntimeError(f'Gemini that bai: {an(loi)}')


BOI_CANH = """Bối cảnh: An làm 2 kênh YouTube (kèm Facebook Reels, TikTok) cho khán giả Việt Nam:
1) Kênh NHẠC THIẾU NHI "Ga Nu Na" – tiếng Việt, trẻ 2–5 tuổi, Made for Kids; ca sĩ chính là bé Na (3 tuổi, váy trắng hoa tím) và anh Ga (8 tuổi, áo ba lỗ vàng số 8) dạng 3D như phim Pixar, sống ở làng biển miền Bắc; bài gốc hoặc đồng dao dân gian + giai điệu mới. Mục tiêu: đủ điều kiện kiếm tiền YouTube (từ 01/02/2027 kênh mới cần 8.000 giờ xem hoặc 20 triệu view Shorts/90 ngày), tránh nội dung "inauthentic/sản xuất hàng loạt".
2) Kênh PHIM HOẠT HÌNH HÀI 3D "GaNuNa" – Na quậy, Ga cục súc với thế giới nhưng hiền với em; tập 5–8 phút + bản 9:16 75–90s; thoại tiếng Việt ngắn; tình anh em, làng quê biển Việt Nam.
Nguyên tắc: chỉ học CẤU TRÚC (hook, nhịp, độ dài, cấu trúc bài/tập, cách đặt tiêu đề) – không lấy giai điệu, lời, nhân vật, tên của người khác."""


def main():
    os.makedirs(f'{M}/IDEAS', exist_ok=True)
    os.makedirs('bao-cao/mmo-sang', exist_ok=True)
    if not KEY:
        tg('❌ MMO trend: thiếu GEMINI_API_KEY trong secrets repo annn-xuong.'); sys.exit(1)
    tuan = f'7 ngày gần nhất tính đến {NGAY}'
    nhac, n1 = gemini(f"""{BOI_CANH}

Tìm kiếm Google thật ({tuan}) rồi viết bằng tiếng Việt, ngắn gọn, có số liệu kèm nguồn:
## A. Trend nhạc thiếu nhi
- 8 video/bài nhạc thiếu nhi đang lên (ưu tiên tiếng Việt: BabyBus Tiếng Việt, POPS Kids, kênh Việt mới nổi; thêm 3 quốc tế), mỗi mục 1 dòng: tên | kênh | nền tảng | view (ghi "chưa rõ" nếu không thấy) | độ dài | hook | vì sao hot.
- 3 nguyên lý cấu trúc rút ra áp dụng ngay cho kênh Ga Nu Na.
- Tin chính sách YouTube/TikTok mới về nội dung trẻ em hoặc AI (nếu có trong 30 ngày; không có thì ghi "không có tin mới").
Không bịa số. Không đề xuất dùng bài có bản quyền.""")
    phim, n2 = gemini(f"""{BOI_CANH}

Tìm kiếm Google thật ({tuan}) rồi viết bằng tiếng Việt, ngắn gọn, có số liệu kèm nguồn:
## B. Trend phim hoạt hình hài 3D cho trẻ em và gia đình
- 8 video/kênh hoạt hình 3D hài (ngắn hoặc dài) đang lên trên YouTube/TikTok/Facebook, ưu tiên kênh dùng AI hoặc kênh nhỏ tăng nhanh, có cả Việt Nam: tên | kênh | nền tảng | view | độ dài | gag/hook 3 giây đầu | vì sao hot.
- 3 nguyên lý gag/nhịp dựng áp dụng ngay cho phim GaNuNa.
Không bịa số.""")
    sang, _ = gemini(f"""{BOI_CANH}

Dựa trên trend dưới đây, đề xuất bằng tiếng Việt:
## C. Phòng Sáng tạo
- K1-1..K1-3: 3 ý bài hát cho kênh Ga Nu Na (tên bài, hook điệp khúc 1 câu, BPM, khuôn: hỏi–đáp/đếm/tích luỹ/vận động/ru, bài học, bối cảnh làng biển + đạo cụ riêng, bài gốc hay đồng dao dân gian).
- K2-1..K2-3: 3 ý tập phim GaNuNa (tên, hook 3s, 3 chặng leo thang, cú troll của Na, kết tình anh em, bối cảnh làng).
- Mỗi ý: độ khó (dễ/vừa/khó) và vì sao thắng. Cuối cùng: "Đề xuất chọn: K1-x, K2-x" + 1 câu lý do.

TREND NHẠC:
{nhac[:6000]}

TREND PHIM:
{phim[:6000]}""", search=False)

    def ds_nguon(ns):
        return '\n'.join(f'- [{t}]({u})' for t, u in ns[:20]) or '- (Gemini không trả nguồn)'
    open(f'{M}/IDEAS/trend-{NGAY}.md', 'w', encoding='utf-8').write(
        f'# Trend {NGAY} (Gemini + Google Search, tự động)\n\n{nhac}\n\n### Nguồn A\n{ds_nguon(n1)}\n\n{phim}\n\n### Nguồn B\n{ds_nguon(n2)}\n')
    open(f'{M}/IDEAS/sang-tao-{NGAY}.md', 'w', encoding='utf-8').write(f'# Phòng Sáng tạo {NGAY}\n\n{sang}\n')
    tom, _ = gemini(f"""Tóm tắt thành báo cáo Telegram TIẾNG VIỆT tối đa 10 dòng, không markdown phức tạp:
dòng 1 "📈 MMO {NGAY}"; 3 dòng trend nhạc nóng nhất; 3 dòng trend phim nóng nhất; 1 dòng tin chính sách (nếu có); 1 dòng "Đề xuất: K1-x …, K2-x …"; 1 dòng "Chi tiết: {M}/IDEAS/trend-{NGAY}.md".

{nhac[:4000]}
{phim[:4000]}
{sang[-1500:]}""", search=False)
    open(f'bao-cao/mmo-sang/{NGAY}.md', 'w', encoding='utf-8').write(tom + '\n')
    tg(tom)
    print('xong')


if __name__ == '__main__':
    try:
        main()
    except HetTimKiem:
        tg(f'⏸ MMO trend {NGAY}: hết lượt tìm kiếm Google miễn phí của Gemini – KHÔNG gửi trend đoán mò. Tự chạy lại lượt sau (06:13 T2/T4/T6) hoặc chạy tay mmo-trend.yml sau 15:00.')
        print('het luot tim kiem'); sys.exit(1)  # 17/12: bao DO de Giam doc MMO thay (truoc day xanh ao)
    except Exception as e:
        tg(f'❌ MMO trend {NGAY} lỗi: {an(e)[:300]}')
        raise
