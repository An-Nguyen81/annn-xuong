"""HỌC TỪ KHO SĂN VIRAL (28/12/2026): gộp các đợt săn, tính đà tăng thật, xếp chủ đề, ra ĐỀ BÀI chung cho kênh nhạc và phim GaNa.

Chạy ngay sau san_viral.py. Không gọi API, không AI, không tốn quota: chỉ tính trên các file <ngày>.json đã có.
Ra: 02_VIRAL/BAI_HOC.json (máy đọc) và BAI_HOC.md (người, Claude, Antigravity đọc TRƯỚC khi viết lời hay kịch bản).
Chỉ học chủ đề và cơ chế. Không chép tên bài, lời, giai điệu, nhân vật.
"""
import datetime as dt
import json
import os
import re
import statistics
import sys
import urllib.parse
import urllib.request
from pathlib import Path

KHO = Path('ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/MMO_INTELLIGENCE_HUB/02_VIRAL')
DONG_DAO = KHO.parent / '02_MUSIC' / 'KHO_DONG_DAO.json'   # bài dân gian: chỉ lấy lời cổ, giai điệu viết mới
KENH_NHO = 60_000          # kênh mới chỉ nên học kênh nhỏ mà nổ; kênh triệu sub nổ nhờ tệp sẵn có
SO_DOT = 4
# chủ đề: (từ khoá, việc bé làm được, gợi ý ghép vào nhà GaNa). Xét theo thứ tự, trúng chủ đề nào trước thì tính chủ đề đó.
CHU_DE = {
    'nghề cứu hộ': (('113', '114', '115', 'cứu hộ', 'cứu hỏa', 'cứu hoả', 'cảnh sát', 'bác sĩ', 'công an'), 'giả làm nghề, gọi đúng số', 'Ga làm "đội cứu hộ" cho đồ trong nhà Bà'),
    'việc nhà, nếp sống': (('rửa tay', 'đánh răng', 'dọn', 'tắm', 'gấp', 'rửa'), 'làm theo từng bước, đếm', 'rửa chén, quét sân, gấp chăn cùng Ba và Bà'),
    'bà, mẹ, cô': (('bà', 'mẹ', 'cô giáo', 'cô và', 'gia đình', 'ông'), 'ôm, thưa, khoe người thân', 'chuyện thật của Bà với Ga và Na'),
    'chú bộ đội': (('bộ đội',), 'bước đều, chào', 'Ga tập đi đều trong sân'),
    'trốn tìm, ú òa': (('ú òa', 'trốn tìm', 'nấp', 'gõ cửa'), 'che mặt, đếm ba, òa', 'Na trốn sau lu nước, Bà giả vờ không thấy'),
    'đố quả, màu, số': (('quả', 'màu', 'color', 'hình khối', 'đếm', '1 2 3', 'số'), 'đoán rồi hét đáp án', 'đố cây ổi nhà Bà'),
    'con vật': (('con vịt', 'gà', 'mèo', 'cún', 'chó', 'khỉ', 'lợn', 'ếch', 'thỏ', 'duck', 'cá'), 'bắt chước tiếng kêu', 'con gà của Bà phá đám'),
    'dịp lễ': (('halloween', 'tết', 'noel', 'giáng sinh', 'trung thu'), 'hát theo mùa', 'gắn đúng lịch lễ Việt'),
}


def doc_dot(kho=KHO):
    """[(ngày, {id: video})] các đợt gần nhất, cũ trước."""
    ds = sorted(f for f in Path(kho).glob('*.json') if re.fullmatch(r'\d{4}-\d\d-\d\d', f.stem))[-SO_DOT:]
    return [(f.stem, {x['id']: x for x in json.loads(f.read_text(encoding='utf-8'))}) for f in ds]


def da_tang(dot):
    """Thêm 'da_tang' = view thêm mỗi ngày, tính từ đợt gần nhất trước đó có video này. Video mới xuất hiện dùng view/ngày từ lúc đăng."""
    if not dot:
        return []
    ngay, moi = dot[-1]; ra = []
    for i, x in moi.items():
        cu = next(((n, d[i]) for n, d in reversed(dot[:-1]) if i in d), None)
        so = (dt.date.fromisoformat(ngay) - dt.date.fromisoformat(cu[0])).days if cu else 0
        ra.append({**x, 'da_tang': round(max(0, x['view'] - cu[1]['view']) / so) if so else x['view_ngay'], 'moi': not cu})
    return ra


def chu_de(ten):
    t = f' {re.sub(r"[^0-9a-zà-ỹđ ]", " ", ten.lower())} '
    t = re.sub(r'\s+', ' ', t)
    return next((k for k, (tu, *_) in CHU_DE.items() if any(f' {w} ' in t for w in tu)), 'khác')


def bai_hoc(dot):
    vs = [{**x, 'chu_de': chu_de(x['tieu_de'])} for x in da_tang(dot)]
    nho = [x for x in vs if x['sub'] < KENH_NHO and x['da_tang'] > 0]
    kq = {'ngay': dot[-1][0] if dot else None, 'so_dot': len(dot), 'so_video': len(vs), 'so_kenh_nho': len(nho), 'mang': {}, 'chu_de': []}
    for mang in ('nhac_thieu_nhi', 'phim_hai', 'ky_nang_an_toan'):
        ds = sorted((x for x in nho if x['mang'] == mang), key=lambda x: -x['da_tang'])
        kq['mang'][mang] = {'giay_trung_vi': statistics.median(x['giay'] for x in ds) if ds else None,
                            'top': [{k: x[k] for k in ('id', 'tieu_de', 'kenh', 'view', 'sub', 'da_tang', 'giay', 'chu_de', 'moi', 'url')} for x in ds[:8]]}
    for ten in CHU_DE:
        ds = [x for x in nho if x['chu_de'] == ten]
        if ds:
            kq['chu_de'].append({'ten': ten, 'so_video': len(ds), 'so_kenh': len({x['kenh'] for x in ds}), 'da_tang': sum(x['da_tang'] for x in ds),
                                 'be_lam': CHU_DE[ten][1], 'ghep_gana': CHU_DE[ten][2]})
    # một video nổ có thể là may; nhiều KÊNH cùng nổ một chủ đề mới là cầu thật -> xếp theo số kênh trước
    kq['chu_de'].sort(key=lambda c: (-min(c['so_kenh'], 4), -c['da_tang']))
    kq['de_bai'] = [{'chu_de': c['ten'], 'be_lam': c['be_lam'], 'ghep_gana': c['ghep_gana'], 'ly_do': f"{c['so_kenh']} kênh nhỏ cùng nổ, thêm {c['da_tang']:,} view/ngày"} for c in kq['chu_de'][:3]]
    return kq


def dong_dao(bai, thang, so=3):
    """Bài đồng dao nên remix kế tiếp: chưa làm, đúng mùa trước, rồi tới view cao nhất đã có trên YouTube."""
    con = [b for b in bai if not b['da_lam'] and (not b['mua'] or thang in b['mua'])]
    return sorted(con, key=lambda b: (not b['mua'], -b['view_trieu']))[:so]


def viet_md(k):
    o = [f"# Bài học viral {k['ngay']} (tự tính từ {k['so_dot']} đợt săn)", '',
         f"Học từ {k['so_kenh_nho']} video của kênh dưới {KENH_NHO:,} sub trong {k['so_video']} video. Đà tăng = view thêm mỗi ngày giữa hai đợt săn.",
         'ĐỌC FILE NÀY TRƯỚC khi viết lời hay kịch bản. Công thức đo từ âm thanh và hình: `../02_MUSIC/CONG_THUC_DO_DUOC.md`. Chỉ học chủ đề và cơ chế, không chép.', '',
         '## Đề bài đề xuất (một đề làm CẢ bài hát lẫn phim ngắn)', *[f"{i}. **{d['chu_de']}**: bé {d['be_lam']}. GaNa: {d['ghep_gana']}. ({d['ly_do']})" for i, d in enumerate(k['de_bai'], 1)], '',
         *(['## Đồng dao nên remix kế tiếp (chỉ dùng lời cổ, giai điệu viết mới, ghi QUYEN.md)', *[f"- **{b['ten']}**: bé {b['be_lam']}. Video cao nhất {b['view_trieu']} triệu view. {b['quyen']}" for b in k.get('dong_dao', [])], ''] if k.get('dong_dao') else []),
         '## Chủ đề', '| Chủ đề | Video | Kênh | View thêm mỗi ngày |', '|---|---|---|---|', *[f"| {c['ten']} | {c['so_video']} | {c['so_kenh']} | {c['da_tang']:,} |" for c in k['chu_de']]]
    for mang, m in k['mang'].items():
        o += ['', f"## {mang}: dài trung vị {m['giay_trung_vi']} giây", '| Video | Kênh | Sub | View | Thêm mỗi ngày | Dài | Chủ đề |', '|---|---|---|---|---|---|---|',
              *[f"| [{x['tieu_de'][:60].replace('|', '/')}]({x['url']}){' (mới)' if x['moi'] else ''} | {x['kenh']} | {x['sub']:,} | {x['view']:,} | {x['da_tang']:,} | {x['giay']}s | {x['chu_de']} |" for x in m['top']]]
    return '\n'.join(o) + '\n'


def bao_telegram(k):
    tok, chat = (os.environ.get(x, '').strip() for x in ('TELEGRAM_BOT_TOKEN', 'TELEGRAM_CHAT_ID'))
    if not (tok and chat and k['de_bai']):
        return
    msg = f"🎯 Đề bài GaNa {k['ngay']} (nhạc và phim dùng chung):\n" + '\n'.join(f"{i}. {d['chu_de']}: bé {d['be_lam']}\n   → {d['ghep_gana']}\n   ({d['ly_do']})" for i, d in enumerate(k['de_bai'], 1))
    if k.get('dong_dao'):
        msg += '\n🎋 Đồng dao nên remix: ' + ', '.join(b['ten'] for b in k['dong_dao'])
    urllib.request.urlopen(f'https://api.telegram.org/bot{tok}/sendMessage', data=urllib.parse.urlencode({'chat_id': chat, 'text': msg}).encode(), timeout=30)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    dot = doc_dot()
    if len(dot) < 2:
        sys.exit('Cần ít nhất 2 đợt săn để tính đà tăng')
    k = bai_hoc(dot)
    if DONG_DAO.exists():
        k['dong_dao'] = dong_dao(json.loads(DONG_DAO.read_text(encoding='utf-8'))['bai'], int(k['ngay'][5:7]))
    (KHO / 'BAI_HOC.json').write_text(json.dumps(k, ensure_ascii=False, indent=1), encoding='utf-8')
    (KHO / 'BAI_HOC.md').write_text(viet_md(k), encoding='utf-8')
    print(viet_md(k)[:3500])
    bao_telegram(k)
