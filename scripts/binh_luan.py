#!/usr/bin/env python3
"""BINH LUAN MOI bang ten kenh GaNa, moi video toi da MOT cau, khong bao gio gui lai khi chua ro ket qua.
  python scripts/binh_luan.py can         in cac cho con thieu binh luan, KHONG gui
  python scripts/binh_luan.py giu-cho     danh dau 'dang_gui' (day so len GitHub truoc khi gui)
  python scripts/binh_luan.py gui         gui nhung cho da danh dau
So: phim-ngan/binh-luan.json {"GN-T01": {"cau": "...", "duyet": "An (chat) ...", "fanpage": {...}, "youtube": {...}}}.
Khoa rieng, KHONG dung khoa dang video: FB_GANA_COMMENT_TOKEN, YT_COMMENT_TOKEN_GANA_TOONS. Thieu khoa = bo qua noi do.
YouTube GaNa Music la noi dung tre em, YouTube tat binh luan, nen chi lam GN-T.
"""
import json, os, re, sys, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kho_phim
from fanpage import BAN_API, Fanpage, LoiDang, che
from youtube_gana import KENH, YouTube

SO = 'phim-ngan/binh-luan.json'
NOI = ('fanpage', 'youtube')
CAU_MAX = 500
LAM_DUOC = (None, 'loi')   # 'loi' = bi tu choi ro rang, gui lai an toan


class TuChoi(Exception):
    """May chu tra loi KHONG nhan: chac chan chua co binh luan."""


class ChuaRo(Exception):
    """Mat mang giua chung hoac loi may chu: co the da len, KHONG tu gui lai."""


def gui_http(yeu_cau, *bi_mat):
    def sach(s):
        for k in bi_mat:
            s = che(s, k)
        return s
    try:
        with urllib.request.urlopen(yeu_cau, timeout=60) as r:
            ma = json.load(r).get('id')
    except urllib.error.HTTPError as e:
        loi = sach(f'{e.code}: {e.read()[:300].decode("utf-8", "replace")}')
        raise (TuChoi if e.code < 500 else ChuaRo)(loi) from None
    except (OSError, ValueError) as e:
        raise ChuaRo(sach(str(e))) from None
    if not ma:
        raise ChuaRo('máy chủ không trả mã bình luận')
    return ma


def ma_video(link):
    return re.split(r'[/=]', link.rstrip('/'))[-1]


def link_da_dang(ma, phim, noi):
    """Link video da cong khai o noi do; None neu chua dang hoac noi do khong nhan binh luan."""
    if noi == 'youtube':
        yt = phim.get('youtube') or {}
        return yt.get('link') if ma.startswith('GN-T') and yt.get('trang_thai') == 'da_dang' and not yt.get('tre_em') else None
    return phim.get('link') if phim.get('trang_thai') == 'da_dang' else None


def can_lam(kho, so, co_khoa, trang_thai=LAM_DUOC):
    """Danh sach (ma, noi) con phai lam."""
    return [(ma, noi) for ma, b in so.items() for noi in NOI
            if ma in kho and b.get('duyet') and 0 < len(b.get('cau', '').strip()) <= CAU_MAX and noi in co_khoa
            and link_da_dang(ma, kho[ma], noi) and (b.get(noi) or {}).get('trang_thai') in trang_thai]


def ghi_ket(so, ma, noi, **ket):
    """Tra ve so MOI."""
    return {**so, ma: {**so[ma], noi: {**ket, 'luc': kho_phim.bay_gio()}}}


def giu_cho(kho, so, co_khoa):
    """Cho 'dang_gui' con sot tu luot bi ngat: khong biet da len chua nen chuyen 'can_xem', khong gui lai."""
    for ma, noi in can_lam(kho, so, NOI, ('dang_gui',)):
        so = ghi_ket(so, ma, noi, trang_thai='can_xem', loi='lượt trước bị ngắt giữa chừng')
    for ma, noi in can_lam(kho, so, co_khoa):
        so = ghi_ket(so, ma, noi, trang_thai='dang_gui')
    return so


def gui_fanpage(page, vid, cau):
    than = urllib.parse.urlencode({'message': cau, 'access_token': page.khoa}).encode()
    return gui_http(urllib.request.Request(f'{page.goc}/{BAN_API}/{vid}/comments', data=than), page.khoa)


def gui_youtube(yt, vid, cau):
    than = {'snippet': {'channelId': yt.ma_kenh, 'videoId': vid, 'topLevelComment': {'snippet': {'textOriginal': cau}}}}
    yeu_cau = yt._co_ve(f'{yt.api}/youtube/v3/commentThreads?part=snippet', json.dumps(than).encode(), 'POST',
                        **{'Content-Type': 'application/json; charset=UTF-8'})
    return gui_http(yeu_cau, yt.ve, yt.khoa, yt.bi_mat)


def tao_kenh(ma, noi):
    """Ket noi va KIEM DUNG KENH truoc khi gui."""
    if noi == 'youtube':
        yt = YouTube(KENH[ma[:4]][0], *(os.environ[k].strip() for k in ('YT_GANA_CLIENT_ID', 'YT_GANA_CLIENT_SECRET', 'YT_COMMENT_TOKEN_GANA_TOONS')))
        yt.kiem_kenh()
        return yt
    page = Fanpage('', os.environ['FB_GANA_COMMENT_TOKEN'].strip(), ten=kho_phim.ten_kenh(ma))
    page.kiem_page()
    return page


def gui(kho, so, co_khoa, tao=tao_kenh, luu=lambda so: None):
    kenh = {}
    for ma, noi in can_lam(kho, so, co_khoa, ('dang_gui',)):
        khoa_kenh = (noi, ma[:4])
        vid = ma_video(link_da_dang(ma, kho[ma], noi))
        try:
            if khoa_kenh not in kenh:
                kenh[khoa_kenh] = tao(ma, noi)
            gui_mot = gui_youtube if noi == 'youtube' else gui_fanpage
            so = ghi_ket(so, ma, noi, trang_thai='da_dang', id=gui_mot(kenh[khoa_kenh], vid, so[ma]['cau'].strip()))
        except (TuChoi, LoiDang) as e:   # LoiDang chi den tu buoc kiem kenh, truoc khi gui
            so = ghi_ket(so, ma, noi, trang_thai='loi', loi=str(e)[:300])
        except ChuaRo as e:
            so = ghi_ket(so, ma, noi, trang_thai='can_xem', loi=str(e)[:300])
        luu(so)
        print(ma, noi, so[ma][noi]['trang_thai'], so[ma][noi].get('loi', ''))
    return so


def noi_co_khoa():
    co = lambda *ten: all(os.environ.get(t, '').strip() for t in ten)
    return [n for n, c in (('fanpage', co('FB_GANA_COMMENT_TOKEN')),
                           ('youtube', co('YT_GANA_CLIENT_ID', 'YT_GANA_CLIENT_SECRET', 'YT_COMMENT_TOKEN_GANA_TOONS'))) if c]


def main(viec):
    kho, so, co = kho_phim.doc(), kho_phim.doc(SO), noi_co_khoa()
    if viec == 'can':
        print('co khoa:', ', '.join(co) or 'chua co'); print('con thieu:', can_lam(kho, so, NOI))
    elif viec == 'giu-cho':
        kho_phim.ghi(giu_cho(kho, so, co), SO)
    elif viec == 'gui':
        gui(kho, so, co, luu=lambda s: kho_phim.ghi(s, SO))
    else:
        sys.exit('Lệnh lạ: ' + viec)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'can')
