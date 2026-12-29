#!/usr/bin/env python3
"""DUYET QUA TELEGRAM -> TU DANG.
An nhan trong chat bot:  "duyet TT-20261207"  |  "duyệt XCG-T02"  |  "duyet het"  (duyet moi san pham dang cho)
Script doc tin moi (getUpdates), tim san pham trong KHO_SAN_PHAM.md con "chưa đăng", doi thanh "đã duyệt <ngay>",
roi goi workflow dang-youtube.yml cho tung san pham (ban dai + Shorts trong youtube.json).
Bien moi truong: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, GH_TOKEN, GITHUB_REPOSITORY.
"""
import json, os, re, subprocess, sys, urllib.request, urllib.parse
from datetime import datetime, timezone, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True   # nhip tim "git add -A", khong de lot __pycache__
import duyet_phim

KHO = 'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KHO_SAN_PHAM.md'
GOC = 'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING'
TOK = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
CHAT = os.environ.get('TELEGRAM_CHAT_ID', '').strip()
MOC = '_he-thong/tg_offset.txt'   # update_id da xu ly (de khong duyet lai)
INBOX = '_he-thong/tg_inbox.jsonl'     # moi tin cua An (de khong mat tin khong phai lenh)
HANG_LINK = '_he-thong/link_queue.jsonl'  # link cho hoc_link.py phan tich
VN = timezone(timedelta(hours=7))
LENH_RE = r'^/?(duy[eệ]t|đăng|dang|ok)\s+(.+)$'
# Lenh dung/lam lai cho xuong (ghi nguyen van vao inbox de Giam doc doc, xuong khong can mo Telegram Web)
XUONG_RE = r'^/?(d[ừu]ng|stop|ch[êe]|l[àa]m l[ạa]i|s[ửu]a)\s+(T1|T2|GNN|MV|phim)'
# Duyet NHAC (chua dang): "nghe dat TT-20261215" -> DUYET.md ; "nghe bo TT-20261215" -> BO_QUA.md
NGHE_RE = r'^/?(nghe|nhạc|nhac)\s+(đạt|dat|ok|bỏ|bo|không|khong)\s+(TT-[\w-]+)'


def duyet_nhac(t):
    k = re.match(NGHE_RE, t, re.I)
    if not k:
        return False
    ma = k.group(3).upper()
    dat = k.group(2).lower() in ('đạt', 'dat', 'ok')
    d = tim_thu_muc(ma)
    if not d:
        gui(f'⚠️ Không thấy bài {ma}.'); return True
    ngay = datetime.now(VN).strftime('%Y-%m-%d %H:%M')
    ten = 'DUYET.md' if dat else 'BO_QUA.md'
    with open(os.path.join(d, ten), 'w', encoding='utf-8') as fh:
        fh.write(f'# {ma} – {"An nghe: ĐẠT" if dat else "An: BỎ"} ({ngay}, qua Telegram)\n')
    gui(f'🎵 {ma}: ' + ('đã ghi ĐẠT – dây chuyền được viết bài kế tiếp. Video vẫn chờ lệnh "duyet" mới đăng.' if dat else 'đã BỎ – dây chuyền chuyển bài khác.'))
    return True


def tg(method, **p):
    url = f'https://api.telegram.org/bot{TOK}/{method}'
    data = urllib.parse.urlencode(p).encode()
    with urllib.request.urlopen(url, data=data, timeout=30) as r:
        return json.load(r)


def gui(txt):
    try:
        tg('sendMessage', chat_id=CHAT, text=txt, disable_web_page_preview='true')
    except Exception as e:
        print('tg loi', e)


def trich_url(m):
    """Lay URL http(s) trong tin: entities url/text_link (offset UTF-16) + regex du phong."""
    t = m.get('text') or m.get('caption') or ''
    ents = (m.get('entities') or []) + (m.get('caption_entities') or [])
    b = t.encode('utf-16-le')
    ra = []
    for e in ents:
        if e.get('type') == 'text_link' and e.get('url'):
            ra.append(e['url'])
        elif e.get('type') == 'url':
            o, n = e.get('offset', 0), e.get('length', 0)
            ra.append(b[2 * o:2 * (o + n)].decode('utf-16-le', 'ignore'))
    ra += re.findall(r'https?://[^\s<>"\'）)]+', t)
    kq = []
    for u in ra:
        u = u.strip().rstrip('.,;!?')
        if not re.match(r'^https?://', u, re.I):
            u = 'https://' + u if re.match(r'^[\w.-]+\.[a-z]{2,}', u, re.I) else ''
        if u and u not in kq:
            kq.append(u)
    return kq


def ghi_dong(f, obj):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, 'a', encoding='utf-8') as fh:
        fh.write(json.dumps(obj, ensure_ascii=False) + '\n')


def nhan_link(u, m, url_cu):
    """Ghi inbox + them link moi vao hang. Tra ve so link moi."""
    t = (m.get('text') or m.get('caption') or '').strip()
    ngay = datetime.fromtimestamp(m.get('date', 0), VN).isoformat(timespec='seconds')
    # Repo CONG KHAI: tin rieng cua An (khong phai lenh, khong co link) chi ghi la co tin, khong ghi noi dung.
    cong_khai_duoc = re.match(LENH_RE, t, re.I) or re.match(XUONG_RE, t, re.I) or trich_url(m)
    ghi_dong(INBOX, {'update_id': u['update_id'], 'date': ngay, 'text': t if cong_khai_duoc else '(tin riêng, không lưu)'})
    if re.match(LENH_RE, t, re.I):
        return 0
    so = 0
    for j, url in enumerate(trich_url(m)):
        if url in url_cu:
            continue
        url_cu.add(url)
        text_kem = t.replace(url, '').strip()
        ghi_dong(HANG_LINK, {'id': f"L{u['update_id']}" + (f'_{j}' if j else ''), 'url': url,
                             'text_kem': text_kem, 'date': ngay, 'trang_thai': 'cho'})
        gui('📥 Đã nhận link, đang phân tích: ' + (url if len(url) <= 60 else url[:57] + '...'))
        so += 1
    return so


def duyet_phim_ngan(u):
    """Nut bam hoac lenh cho phim ngan GN-Txx. Tra ve True neu da xu ly."""
    nut = u.get('callback_query')
    if nut:
        if str(((nut.get('message') or {}).get('chat') or {}).get('id')) != CHAT:
            return True
        lenh = duyet_phim.hieu(nut.get('data'), True)
        try:
            tg('answerCallbackQuery', callback_query_id=nut['id'])
        except Exception:
            pass  # nut bam qua lau thi Telegram het nhan tra loi; tin nhan ben duoi van toi
    else:
        lenh = duyet_phim.hieu((u.get('message') or {}).get('text'), False)
    if lenh:
        duyet_phim.xu_ly(lenh, gui)
    return bool(nut or lenh)


def tim_thu_muc(ma):
    for root, dirs, _ in os.walk(GOC):
        if os.path.basename(root) == ma:
            return root
    return None


def main():
    if not TOK or not CHAT:
        print('thieu telegram'); return
    off = int(open(MOC).read().strip()) if os.path.exists(MOC) else 0
    r = tg('getUpdates', offset=off + 1, timeout=0, allowed_updates='["message","callback_query"]')
    lenh = []
    moi = off
    url_cu = set()
    if os.path.exists(HANG_LINK):
        for d in open(HANG_LINK, encoding='utf-8'):
            try:
                url_cu.add(json.loads(d)['url'])
            except Exception:
                pass
    link_moi = 0
    for u in r.get('result', []):
        moi = max(moi, u['update_id'])
        m = u.get('message') or {}
        if not u.get('callback_query') and str(m.get('chat', {}).get('id')) != CHAT:
            continue
        try:
            if duyet_phim_ngan(u):
                continue
        except Exception as e:
            print('loi duyet phim ngan', type(e).__name__)
            gui('⚠️ Chưa xử lý được lệnh duyệt phim, Bro bấm lại giúp.')
            continue
        try:
            link_moi += nhan_link(u, m, url_cu)
        except Exception as e:
            print('loi ghi inbox/link', e)
        t = (m.get('text') or '').strip()
        try:
            if duyet_nhac(t):
                continue
        except Exception as e:
            print('loi duyet nhac', e)
        k = re.match(LENH_RE, t, re.I)
        if k:
            lenh += re.split(r'[\s,]+', k.group(2).strip())
    if moi != off:
        open(MOC, 'w').write(str(moi))
    if link_moi:
        subprocess.run(['gh', 'workflow', 'run', 'hoc-link.yml', '-R', os.environ.get('GITHUB_REPOSITORY', '')],
                       check=False)
    if not lenh or not os.path.exists(KHO):
        print('khong co lenh duyet'); return
    rows = open(KHO, encoding='utf-8').read().split('\n')
    het = any(x.lower() in ('het', 'hết', 'all', 'tatca', 'tất') for x in lenh)
    ma_can = {x.upper() for x in lenh}
    hom_nay = (datetime.now(timezone.utc) + timedelta(hours=7)).strftime('%d/%m')
    moi_nhat = {}
    for i, row in enumerate(rows):
        c = [x.strip() for x in row.split('|')]
        if len(c) >= 7 and c[-2] == 'chưa đăng':
            moi_nhat[c[3]] = i
    da = []
    for i, row in enumerate(rows):
        c = [x.strip() for x in row.split('|')]
        if len(c) < 7 or c[-2] != 'chưa đăng':
            continue
        ma = c[3]
        if moi_nhat.get(ma) != i:  # chi dang ban dung moi nhat
            continue
        if not (het or ma.upper() in ma_can):
            continue
        tag = (re.search(r'/releases/tag/([^)\s]+)', row) or [None, None])[1]
        bai = tim_thu_muc(ma)
        kenh = 'phim' if 'XCG' in ma or 'phim' in c[2].lower() else 'nhac'
        if not (tag and bai):
            gui(f'⚠️ Duyệt {ma}: không tìm thấy thư mục hoặc file trong kho.'); continue
        subprocess.run(['gh', 'workflow', 'run', 'dang-youtube.yml', '-R', os.environ['GITHUB_REPOSITORY'],
                        '-f', f'bai={bai}', '-f', f'tag={tag}', '-f', f'kenh={kenh}'], check=False)
        rows[i] = row.replace('| chưa đăng |', f'| đã duyệt {hom_nay} – đang đăng |')
        da.append(ma)
    if da:
        open(KHO, 'w', encoding='utf-8').write('\n'.join(rows))
        gui('✅ Đã nhận duyệt: ' + ', '.join(da) + '. Đang đăng bản dài + Shorts, xong sẽ báo link.')
    else:
        gui('🤔 Không thấy sản phẩm nào đang chờ khớp với: ' + ' '.join(lenh) + '. Gõ "duyet het" để duyệt tất cả.')


if __name__ == '__main__':
    main()
