#!/usr/bin/env python3
"""DUYET QUA TELEGRAM -> TU DANG.
An nhan trong chat bot:  "duyet TT-20261207"  |  "duyệt XCG-T02"  |  "duyet het"  (duyet moi san pham dang cho)
Script doc tin moi (getUpdates), tim san pham trong KHO_SAN_PHAM.md con "chưa đăng", doi thanh "đã duyệt <ngay>",
roi goi workflow dang-youtube.yml cho tung san pham (ban dai + Shorts trong youtube.json).
Bien moi truong: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, GH_TOKEN, GITHUB_REPOSITORY.
"""
import json, os, re, subprocess, sys, urllib.request, urllib.parse
from datetime import datetime, timezone, timedelta

KHO = 'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KHO_SAN_PHAM.md'
GOC = 'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING'
TOK = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
CHAT = os.environ.get('TELEGRAM_CHAT_ID', '').strip()
MOC = '_he-thong/tg_offset.txt'   # update_id da xu ly (de khong duyet lai)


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


def tim_thu_muc(ma):
    for root, dirs, _ in os.walk(GOC):
        if os.path.basename(root) == ma:
            return root
    return None


def main():
    if not TOK or not CHAT:
        print('thieu telegram'); return
    off = int(open(MOC).read().strip()) if os.path.exists(MOC) else 0
    r = tg('getUpdates', offset=off + 1, timeout=0, allowed_updates='["message"]')
    lenh = []
    moi = off
    for u in r.get('result', []):
        moi = max(moi, u['update_id'])
        m = u.get('message') or {}
        if str(m.get('chat', {}).get('id')) != CHAT:
            continue
        t = (m.get('text') or '').strip()
        k = re.match(r'^/?(duy[eệ]t|đăng|dang|ok)\s+(.+)$', t, re.I)
        if k:
            lenh += re.split(r'[\s,]+', k.group(2).strip())
    if moi != off:
        open(MOC, 'w').write(str(moi))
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
