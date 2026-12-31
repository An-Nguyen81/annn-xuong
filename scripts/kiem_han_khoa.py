#!/usr/bin/env python3
"""KIEM 4 TRANG GANA: khoa dung trang khong, con han bao lau. Chi doc, KHONG dang, KHONG in khoa.
  python scripts/kiem_han_khoa.py     thoat 1 neu co trang hong khoa"""
import os, sys, time, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fanpage, youtube_gana

NGAY = 86400


def loi_han(giay):
    """giay: so giay con lai; None hoac 0 = khong ghi han."""
    return f'còn {giay / NGAY:.1f} ngày' if giay else 'không có ngày hết hạn'


def han_facebook(page, khoa, bay_gio):
    q = urllib.parse.urlencode({'input_token': khoa, 'access_token': khoa})
    d = page._goi(urllib.request.Request(f'{page.goc}/{fanpage.BAN_API}/debug_token?{q}'), 30).get('data', {})
    con = lambda k: max(1, d[k] - bay_gio) if d.get(k) else None
    return f"{d.get('type')}, khoá {loi_han(con('expires_at'))}, quyền dữ liệu {loi_han(con('data_access_expires_at'))}"


def han_youtube(yt):
    than = urllib.parse.urlencode({'client_id': yt.cid, 'client_secret': yt.bi_mat, 'refresh_token': yt.khoa, 'grant_type': 'refresh_token'}).encode()
    return 'khoá ' + loi_han(yt._goi(urllib.request.Request(yt.xin_ve, data=than))[0].get('refresh_token_expires_in'))


def kiem_facebook(tao):
    page = tao()
    khoa = page.khoa   # kiem_page doi sang khoa Page, giu lai khoa goc de hoi han
    return page.kiem_page(), han_facebook(page, khoa, int(time.time()))


def kiem_youtube(ma):
    yt = youtube_gana.tu_moi_truong(ma)
    return yt.kiem_kenh(), han_youtube(yt)


def main():
    hong = 0
    for ten, viec in (('Fanpage Toons', lambda: kiem_facebook(fanpage.tu_moi_truong)), ('Fanpage Music', lambda: kiem_facebook(fanpage.music_tu_moi_truong)),
                      ('YouTube Toons', lambda: kiem_youtube('GN-T01')), ('YouTube Music', lambda: kiem_youtube('GN-M01'))):
        try:
            print('OK  ', ten, '|', ' | '.join(viec()))
        except fanpage.LoiDang as e:
            hong = 1
            print('HONG', ten, '|', e)
    return hong


if __name__ == '__main__':
    sys.exit(main())
