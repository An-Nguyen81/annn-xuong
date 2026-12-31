#!/usr/bin/env python3
"""DANG PHIM/NHAC NGAN LEN YOUTUBE GANA (YouTube Data API v3, chi dung thu vien chuan).
  python scripts/youtube_gana.py kiem <ma>             kiem khoa dung kenh, KHONG dang
  python scripts/youtube_gana.py da-duyet <ma>         thoat 0 neu An da bam dung ban cho YouTube
  python scripts/youtube_gana.py danh-dau <ma>         giu cho (chay truoc khi dang)
  python scripts/youtube_gana.py dang <ma> <tep.mp4>   tai len va cong khai
So: phim-ngan/kho-phim.json, moi ma co the co khoi rieng "youtube" (tach khoi trang thai Fanpage):
  {"tieu_de","mo_ta","the","danh_muc","tre_em","trang_thai","duyet"}. Khong co khoi nay = khong len YouTube.
Bien: YT_GANA_CLIENT_ID, YT_GANA_CLIENT_SECRET, YT_REFRESH_TOKEN_GANA_MUSIC | _TOONS; mo khoa YT_MUSIC_MO_DANG | YT_TOONS_MO_DANG = 1.
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kho_phim
from fanpage import ChuaRo, LoiDang, che, van_tay

KENH = {'GN-T': ('UC1rpAJeixGWbiUxTxnD2Qug', 'YT_REFRESH_TOKEN_GANA_TOONS', 'YT_TOONS_MO_DANG'),
        'GN-M': ('UCeUgt0akRD88ewIUcdc2Rrw', 'YT_REFRESH_TOKEN_GANA_MUSIC', 'YT_MUSIC_MO_DANG')}
API, XIN_VE = 'https://www.googleapis.com', 'https://oauth2.googleapis.com/token'
TIEU_DE_MAX, MO_TA_MAX = 100, 5000


def cap_nhat(kho, ma, **doi):
    return kho_phim.cap_nhat(kho, ma, youtube={**kho[ma]['youtube'], **doi})


def duyet(kho, ma, boi):
    return cap_nhat(kho, ma, duyet={'luc': kho_phim.bay_gio(), 'boi': boi, 'sha256': kho[ma]['sha256']})


def ly_do_chan(phim):
    """Danh sach ly do CHUA duoc len YouTube (rong = duoc)."""
    yt = phim.get('youtube')
    if not yt:
        return ['chưa soạn phần YouTube']
    ly = []
    if yt.get('trang_thai') not in kho_phim.DANG_DUOC:
        ly.append(f"YouTube đang ở trạng thái '{yt.get('trang_thai')}'")
    if (yt.get('duyet') or {}).get('sha256') != phim['sha256']:
        ly.append('An chưa bấm duyệt đăng YouTube cho đúng bản này')
    td, mt = yt.get('tieu_de', '').strip(), yt.get('mo_ta', '')
    if not td or len(td) > TIEU_DE_MAX or set(td) & set('<>'):
        ly.append('tiêu đề trống, quá dài hoặc có dấu < >')
    if not mt.strip() or len(mt.encode()) > MO_TA_MAX or set(mt) & set('<>'):
        ly.append('mô tả trống, quá dài hoặc có dấu < >')
    if not isinstance(yt.get('tre_em'), bool):
        ly.append('chưa ghi rõ nội dung dành cho trẻ em hay không')
    if not yt.get('danh_muc'):
        ly.append('chưa chọn danh mục')
    return ly


class YouTube:
    def __init__(self, ma_kenh, cid, bi_mat, khoa, api=API, xin_ve=XIN_VE):
        self.ma_kenh, self.cid, self.bi_mat, self.khoa = ma_kenh, cid, bi_mat, khoa
        self.api, self.xin_ve, self.ve = api, xin_ve, ''

    def _goi(self, yc, han=60):
        """Tra ve (than JSON, tieu de phan hoi). Loi khong bao gio in khoa."""
        try:
            with urllib.request.urlopen(yc, timeout=han) as r:
                return json.loads(r.read() or b'{}'), r.headers
        except urllib.error.HTTPError as e:
            ly = e.read()[:400].decode('utf-8', 'replace')
        except (OSError, ValueError) as e:
            ly = str(e)
        for k in (self.khoa, self.bi_mat, self.ve):
            ly = che(ly, k)
        raise LoiDang('YouTube báo: ' + ly) from None

    def _co_ve(self, url, data=None, cach=None, **dau):
        return urllib.request.Request(url, data=data, method=cach, headers={'Authorization': 'Bearer ' + self.ve, **dau})

    def kiem_kenh(self):
        than = urllib.parse.urlencode({'client_id': self.cid, 'client_secret': self.bi_mat, 'refresh_token': self.khoa,
                                       'grant_type': 'refresh_token'}).encode()
        self.ve = self._goi(urllib.request.Request(self.xin_ve, data=than))[0].get('access_token', '')
        if not self.ve:
            raise LoiDang('Google không cấp vé vào.')
        muc = self._goi(self._co_ve(f'{self.api}/youtube/v3/channels?part=snippet&mine=true'))[0].get('items', [])
        if [k['id'] for k in muc] != [self.ma_kenh]:
            raise LoiDang('Khoá không thuộc đúng kênh GaNa, dừng để khỏi đăng nhầm.')
        return muc[0]['snippet']['title']

    def tai_len(self, tep, yt):
        thong_tin = {'snippet': {'title': yt['tieu_de'].strip(), 'description': yt['mo_ta'], 'tags': yt.get('the', []),
                                 'categoryId': str(yt['danh_muc']), 'defaultLanguage': 'vi', 'defaultAudioLanguage': 'vi'},
                     'status': {'privacyStatus': 'public', 'selfDeclaredMadeForKids': yt['tre_em'],
                                'containsSyntheticMedia': True}}
        _, dau = self._goi(self._co_ve(
            f'{self.api}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', json.dumps(thong_tin).encode(),
            **{'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': 'video/mp4',
               'X-Upload-Content-Length': str(os.path.getsize(tep))}))
        noi = dau.get('Location') or ''
        if not noi.startswith(self.api + '/'):
            raise LoiDang('YouTube không trả địa chỉ tải lên hợp lệ.')
        with open(tep, 'rb') as f:
            yc = self._co_ve(noi, f.read(), 'PUT', **{'Content-Type': 'video/mp4'})
        try:   # tu day video co the da len: hong thi KHONG tu dang lai
            d = self._goi(yc, 900)[0]
        except LoiDang as e:
            raise ChuaRo(str(e)) from None
        if not d.get('id'):
            raise ChuaRo('YouTube không trả mã video.')
        return d['id'], (d.get('status') or {}).get('privacyStatus')


def dang(ma, tep, kenh, mo, duong_dan=kho_phim.DUONG_DAN):
    """Dang mot ma. So phai dang o 'dang_dang' (da day len GitHub) de may khac khong dang trung."""
    kho = kho_phim.doc(duong_dan)
    phim = kho[ma]
    yt = phim.get('youtube') or {}
    if kenh.ma_kenh != KENH[ma[:4]][0]:
        raise LoiDang(f'{ma} không thuộc kênh này.')
    if not mo:
        raise LoiDang('Đang khoá đăng YouTube.')
    if yt.get('trang_thai') != 'dang_dang':
        raise LoiDang('Chưa giữ chỗ để đăng.')
    try:
        ly = ly_do_chan({**phim, 'youtube': {**yt, 'trang_thai': 'cho_dang'}})
        if ly:
            raise LoiDang('; '.join(ly))
        if van_tay(tep) != phim['sha256']:
            raise LoiDang('Tệp phim không phải bản An đã duyệt.')
        kenh.kiem_kenh()
        vid, che_do = kenh.tai_len(tep, yt)
    except (LoiDang, ChuaRo) as e:
        kho_phim.ghi(cap_nhat(kho, ma, trang_thai='can_xem' if isinstance(e, ChuaRo) else 'loi', loi=str(e)), duong_dan)
        raise
    link = f'https://youtu.be/{vid}'
    if che_do != 'public':
        loi = f'{link} đã tải lên nhưng YouTube để chế độ {che_do}, chưa công khai'
        kho_phim.ghi(cap_nhat(kho, ma, trang_thai='can_xem', link=link, loi=loi), duong_dan)
        raise ChuaRo(loi)
    kho_phim.ghi(cap_nhat(kho, ma, trang_thai='da_dang', loi=None, link=link, dang_luc=kho_phim.bay_gio()), duong_dan)
    return link


def tu_moi_truong(ma):
    ma_kenh, bien, _ = KENH[ma[:4]]
    gia = [os.environ.get(k, '').strip() for k in ('YT_GANA_CLIENT_ID', 'YT_GANA_CLIENT_SECRET', bien)]
    if not all(gia):
        raise LoiDang(f'Chưa có khoá YouTube của {kho_phim.ten_kenh(ma)}.')
    return YouTube(ma_kenh, *gia)


def main(a):
    viec, ma = a[0], a[1]
    if viec == 'kiem':
        print('Khoá đúng kênh:', tu_moi_truong(ma).kiem_kenh()); return
    if viec == 'dang':
        print(dang(ma, a[2], tu_moi_truong(ma), os.environ.get(KENH[ma[:4]][2]) == '1')); return
    kho = kho_phim.doc()
    if ma not in kho:
        raise LoiDang(f'Không có mã {ma} trong kho.')
    ly = ly_do_chan(kho[ma])
    if ly:
        raise LoiDang('; '.join(ly))
    if viec == 'danh-dau':
        kho_phim.ghi(cap_nhat(kho, ma, trang_thai='dang_dang', loi=None))
    elif viec != 'da-duyet':
        raise LoiDang('Lệnh lạ: ' + viec)


if __name__ == '__main__':
    try:
        main(sys.argv[1:])
    except (LoiDang, ChuaRo) as e:
        print(e)
        sys.exit(3 if isinstance(e, ChuaRo) else 2)
