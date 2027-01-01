#!/usr/bin/env python3
"""DANG PHIM NGAN LEN FANPAGE GANA TOONS (Reels API cua Meta).
  python scripts/fanpage.py da-duyet <ma>        thoat 0 neu An da duyet dung ban
  python scripts/fanpage.py page                 kiem khoa Page, KHONG dang
  python scripts/fanpage.py page-music            tim va kiem Page GaNa Music, KHONG dang
  python scripts/fanpage.py xem-music <so video>  hoi trang thai 1 thuoc phim tren GaNa Music, KHONG dang
  python scripts/fanpage.py danh-dau <ma>        ghi 'dang_dang' vao so (chay truoc khi dang)
  python scripts/fanpage.py dang <ma> <tep.mp4>  dang cong khai
Bien: FB_GANA_PAGE_ID, FB_GANA_PAGE_TOKEN, FB_GANA_MO_DANG (phai = 1 moi dang).
Ma GN-T.. chi len GaNa Toons; GN-M.. chi len GaNa Music, khoa rieng FB_MUSIC_MO_DANG.
KHONG dung khoa Fanpage bat dong san: ten Page phai dung "GaNa Toons" hoac "GaNa Music", sai la dung.
Music: FB_MUSIC_PAGE_TOKEN; chua co thi thu khoa GaNa Tool dang dung (FB_GANA_PAGE_TOKEN).
"""
import hashlib, json, os, sys, time, uuid, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kho_phim

BAN_API = 'v27.0'
GOC = 'https://graph.facebook.com'
MAY_TAI = 'https://rupload.facebook.com/'
MAY_VIDEO = 'https://graph-video.facebook.com'   # video dai: tai tung khuc
THU_KHUC = 3
TEN_TOONS, TEN_MUSIC = kho_phim.TEN_TOONS, kho_phim.TEN_MUSIC
CHO_GIAY, SO_LAN_CHO = 15, 60
DA_XONG = ('complete', 'completed')   # Facebook that tra 'complete' (do 31/12/2026)


class LoiDang(Exception):
    """Hong truoc buoc cong khai: dang lai an toan."""


class ChuaRo(Exception):
    """Da goi buoc cong khai nhung chua chac ket qua: KHONG tu dang lai."""


def che(chu, khoa):
    return str(chu).replace(khoa, '***') if khoa else str(chu)


class Fanpage:
    def __init__(self, page_id, khoa, goc=GOC, may_tai=MAY_TAI, cho=CHO_GIAY, so_lan=SO_LAN_CHO, ten=TEN_TOONS,
                 may_video=MAY_VIDEO):
        self.may_video = may_video
        self.page_id, self.khoa, self.goc, self.may_tai = page_id, khoa, goc, may_tai
        self.cho, self.so_lan, self.ten = cho, so_lan, ten

    def _goi(self, yeu_cau, han):
        try:
            with urllib.request.urlopen(yeu_cau, timeout=han) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            raise LoiDang(che(f'Facebook báo {e.code}: {e.read()[:400].decode("utf-8", "replace")}', self.khoa)) from None
        except (OSError, ValueError) as e:
            raise LoiDang(che(f'Không gọi được Facebook: {e}', self.khoa)) from None

    def _lay(self, duong, truong):
        q = urllib.parse.urlencode({'fields': truong, 'access_token': self.khoa})
        return self._goi(urllib.request.Request(f'{self.goc}/{BAN_API}/{duong}?{q}'), 30)

    def _gui(self, duong, **p):
        than = urllib.parse.urlencode({**p, 'access_token': self.khoa}).encode()
        return self._goi(urllib.request.Request(f'{self.goc}/{BAN_API}/{duong}', data=than), 60)

    def kiem_page(self):
        """Nhan ca khoa Page lan khoa nguoi dung he thong (tu doi sang khoa Page)."""
        if not self.page_id:
            self.tim_page()
        p = self._lay(self.page_id, 'id,name,access_token')
        if str(p.get('id')) != str(self.page_id) or not p.get('access_token'):
            raise LoiDang('Khoá chưa có quyền đăng trên Page này.')
        if p.get('name', '').strip().lower() != self.ten.lower():
            raise LoiDang(f"Page tên '{p.get('name')}' không phải {self.ten}, dừng để khỏi đăng nhầm.")
        self.khoa = p['access_token']
        return p['name']

    def tim_page(self):
        """Tim ma so Page theo ten trong cac Page ma khoa nay duoc giao."""
        ds = self._lay('me/accounts', 'id,name').get('data', [])
        khop = [p['id'] for p in ds if p.get('name', '').strip().lower() == self.ten.lower()]
        if len(khop) != 1:
            raise LoiDang(f'GaNa Tool chưa được giao trang {self.ten} (khoá đang thấy {len(ds)} trang).')
        self.page_id = khop[0]
        return self.page_id

    def tai_len(self, tep):
        d = self._gui(f'{self.page_id}/video_reels', upload_phase='start')
        vid, url = str(d.get('video_id', '')), d.get('upload_url', '')
        if not vid or not url.startswith(self.may_tai):
            raise LoiDang('Facebook không trả địa chỉ tải lên hợp lệ.')
        with open(tep, 'rb') as f:
            than = f.read()
        r = self._goi(urllib.request.Request(url, data=than, headers={
            'Authorization': f'OAuth {self.khoa}', 'offset': '0', 'file_size': str(len(than)),
            'Content-Type': 'application/octet-stream'}), 600)
        if not r.get('success'):
            raise LoiDang('Tải phim lên không thành công.')
        return vid

    def cong_khai(self, vid, ten, loi):
        try:
            r = self._gui(f'{self.page_id}/video_reels', upload_phase='finish', video_id=vid,
                          video_state='PUBLISHED', title=ten, description=loi)
        except LoiDang as e:
            raise ChuaRo(str(e)) from None
        if not r.get('success'):
            raise ChuaRo('Facebook không xác nhận bước công khai.')

    def _gui_video(self, khuc=None, **p):
        """Goi /{page}/videos dang multipart; khuc = bytes cua mot doan phim."""
        ranh = uuid.uuid4().hex
        than = b''.join(f'--{ranh}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
                        for k, v in {**p, 'access_token': self.khoa}.items())
        if khuc is not None:
            than += (f'--{ranh}\r\nContent-Disposition: form-data; name="video_file_chunk"; filename="khuc.mp4"\r\n'
                     'Content-Type: application/octet-stream\r\n\r\n').encode() + khuc + b'\r\n'
        than += f'--{ranh}--\r\n'.encode()
        return self._goi(urllib.request.Request(f'{self.may_video}/{BAN_API}/{self.page_id}/videos', data=than, headers={
            'Content-Type': f'multipart/form-data; boundary={ranh}'}), 300)

    def _gui_khuc(self, phien, dau, khuc):
        for lan in range(1, THU_KHUC + 1):
            try:
                return self._gui_video(khuc, upload_phase='transfer', upload_session_id=phien, start_offset=dau)
            except LoiDang:
                if lan == THU_KHUC:
                    raise
                time.sleep(self.cho)

    def tai_len_dai(self, tep):
        """Tai video dai theo tung khuc. Chua goi cong_khai_dai thi chua ai thay."""
        co = os.path.getsize(tep)
        d = self._gui_video(upload_phase='start', file_size=co)
        phien, vid = str(d.get('upload_session_id', '')), str(d.get('video_id', ''))
        if not phien or not vid:
            raise LoiDang('Facebook không mở phiên tải video dài.')
        with open(tep, 'rb') as f:
            dau, cuoi = int(d['start_offset']), int(d['end_offset'])
            while dau < cuoi:
                f.seek(dau)
                d = self._gui_khuc(phien, dau, f.read(cuoi - dau))
                moi = int(d['start_offset'])
                if moi <= dau:
                    raise LoiDang('Tải video dài bị đứng, Facebook không nhận thêm khúc.')
                dau, cuoi = moi, int(d['end_offset'])
        if dau != co:
            raise LoiDang(f'Facebook mới nhận {dau}/{co} byte.')
        return vid, phien

    def cong_khai_dai(self, phien, ten, loi):
        try:
            r = self._gui_video(upload_phase='finish', upload_session_id=phien, title=ten, description=loi, published='true')
        except LoiDang as e:
            raise ChuaRo(str(e)) from None
        if not r.get('success'):
            raise ChuaRo('Facebook không xác nhận bước công khai.')

    def cho_xong(self, vid):
        for _ in range(self.so_lan):
            try:
                s = self._lay(vid, 'status,permalink_url')
            except LoiDang:
                s = {}
            tt = s.get('status') or {}
            pha = [tt.get(k) or {} for k in ('uploading_phase', 'processing_phase', 'publishing_phase')]
            if tt.get('video_status') in ('error', 'expired', 'upload_failed') or any(p.get('status') == 'error' for p in pha):
                raise ChuaRo('Facebook báo lỗi khi xử lý phim: ' + che(json.dumps(tt, ensure_ascii=False)[:300], self.khoa))
            if pha[2].get('status') in DA_XONG and pha[2].get('publish_status', 'published') == 'published':
                link = s.get('permalink_url') or f'/reel/{vid}/'
                return link if link.startswith('http') else 'https://www.facebook.com' + link
            time.sleep(self.cho)
        raise ChuaRo('Chờ quá lâu, Facebook chưa báo đăng xong.')


def van_tay(tep):
    h = hashlib.sha256()
    with open(tep, 'rb') as f:
        for khuc in iter(lambda: f.read(1 << 20), b''):
            h.update(khuc)
    return h.hexdigest()


def dang(ma, tep, page, mo_dang, duong_dan=kho_phim.DUONG_DAN):
    """Dang mot tap. So phai dang o 'dang_dang' (da day len GitHub) de may khac khong dang trung."""
    kho = kho_phim.doc(duong_dan)
    phim = kho[ma]
    if page.ten != kho_phim.ten_kenh(ma):
        raise LoiDang(f'{ma} là của {kho_phim.ten_kenh(ma)}, không đăng lên {page.ten}.')
    if not mo_dang:
        raise LoiDang('Đang khoá đăng.')
    if phim['trang_thai'] != 'dang_dang':
        raise LoiDang(f"Trạng thái '{phim['trang_thai']}', chưa giữ chỗ để đăng.")
    try:
        ly = kho_phim.ly_do_chan({**phim, 'trang_thai': 'cho_dang'})
        if ly:
            raise LoiDang('; '.join(ly))
        if van_tay(tep) != phim['sha256']:
            raise LoiDang('Tệp phim không phải bản An đã duyệt.')
        page.kiem_page()
        if phim.get('kieu_fb') == kho_phim.DAI:
            vid, phien = page.tai_len_dai(tep)
            page.cong_khai_dai(phien, phim.get('tieu_de_fb') or phim['ten'], phim['loi_dang'])
        else:
            vid = page.tai_len(tep)
            page.cong_khai(vid, phim['ten'], phim['loi_dang'])
        link = page.cho_xong(vid)
    except LoiDang as e:
        kho_phim.ghi(kho_phim.cap_nhat(kho, ma, trang_thai='loi', loi=str(e)), duong_dan)
        raise
    except ChuaRo as e:
        kho_phim.ghi(kho_phim.cap_nhat(kho, ma, trang_thai='can_xem', loi=str(e)), duong_dan)
        raise
    kho_phim.ghi(kho_phim.cap_nhat(kho, ma, trang_thai='da_dang', loi=None, link=link,
                                   dang_luc=kho_phim.bay_gio()), duong_dan)
    return link


def tu_moi_truong():
    pid, khoa = (os.environ.get(k, '').strip() for k in ('FB_GANA_PAGE_ID', 'FB_GANA_PAGE_TOKEN'))
    if not pid or not khoa:
        raise LoiDang('Chưa có khoá riêng của Page GaNa Toons (FB_GANA_PAGE_ID, FB_GANA_PAGE_TOKEN).')
    return Fanpage(pid, khoa)


def music_tu_moi_truong():
    khoa = next((v for k in ('FB_MUSIC_PAGE_TOKEN', 'FB_GANA_PAGE_TOKEN') if (v := os.environ.get(k, '').strip())), '')
    if not khoa:
        raise LoiDang('Chưa có khoá cho Page GaNa Music.')
    return Fanpage('', khoa, ten=TEN_MUSIC)


def main(a):
    if a[0] == 'page-music':
        page = music_tu_moi_truong()
        print('Khoá đúng Page:', page.kiem_page(), page.page_id); return
    if a[0] == 'xem-music':
        page = music_tu_moi_truong()
        page.kiem_page()
        for truong in ('status', 'permalink_url', 'published'):
            try:
                print(truong, json.dumps(page._lay(a[1], truong), ensure_ascii=False))
            except LoiDang as e:
                print(truong, 'LOI', e)
        return
    if a[0] == 'page':
        print('Khoá đúng Page:', tu_moi_truong().kiem_page()); return
    ma = a[1]
    if a[0] == 'dang':
        page = music_tu_moi_truong() if kho_phim.ten_kenh(ma) == TEN_MUSIC else tu_moi_truong()
        print(dang(ma, a[2], page, os.environ.get(kho_phim.bien_mo_dang(ma)) == '1')); return
    kho = kho_phim.doc()
    if ma not in kho:
        raise LoiDang(f'Không có mã {ma} trong kho.')
    ly = kho_phim.ly_do_chan(kho[ma])
    if ly:
        raise LoiDang('; '.join(ly))
    if a[0] == 'danh-dau':
        kho_phim.ghi(kho_phim.cap_nhat(kho, ma, trang_thai='dang_dang', loi=None))
    elif a[0] != 'da-duyet':
        raise LoiDang('Lệnh lạ: ' + a[0])


if __name__ == '__main__':
    try:
        main(sys.argv[1:])
    except (LoiDang, ChuaRo) as e:
        print(e)
        sys.exit(3 if isinstance(e, ChuaRo) else 2)
