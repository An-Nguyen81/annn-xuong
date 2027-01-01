"""Chay: python -X utf8 -m unittest discover -s tests   (Facebook gia lap, khong cham mang ngoai)"""
import hashlib, json, os, sys, tempfile, threading, unittest, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
os.environ.update(TELEGRAM_BOT_TOKEN='t', TELEGRAM_CHAT_ID='111', GITHUB_REPOSITORY='a/b')
import duyet, duyet_phim, fanpage, gui_duyet_phim, kho_phim

KHOA = 'KHOA-BI-MAT'
PHIM = b'phim gia' * 1000


class FacebookGia(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def tra(self, d, ma=200):
        b = json.dumps(d).encode()
        self.send_response(ma); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        s = self.server
        if '/me/accounts?' in self.path:
            return self.tra({'data': s.trang})
        if '/99?' in self.path:
            return self.tra({'id': '99', 'name': s.ten, **s.quyen})
        s.lan += 1
        pub = {'status': 'complete', 'publish_status': 'published'} if s.lan > 1 else {'status': 'not_started'}
        self.tra({'permalink_url': '/reel/7/', 'status': {'video_status': s.vs, 'publishing_phase': pub}})

    def nhan_dai(self, b):
        s, ranh = self.server, self.headers['Content-Type'].split('boundary=')[1].encode()
        p = {}
        for m in b.split(b'--' + ranh)[1:-1]:
            dau, than = m[2:-2].split(b'\r\n\r\n', 1)
            p[dau.split(b'name="')[1].split(b'"')[0].decode()] = than
        khuc = p.pop('video_file_chunk', None)
        p = {k: v.decode() for k, v in p.items()}; s.goi.append(p)
        if p['upload_phase'] == 'start':
            s.co, s.dai = int(p['file_size']), b''
            return self.tra({'upload_session_id': 'P', 'video_id': '7', 'start_offset': '0', 'end_offset': str(min(4000, s.co))})
        if p['upload_phase'] == 'transfer':
            if s.dung_khuc:
                return self.tra({'start_offset': p['start_offset'], 'end_offset': str(s.co)})
            s.dai += khuc
            return self.tra({'start_offset': str(len(s.dai)), 'end_offset': str(min(len(s.dai) + 4000, s.co))})
        self.tra({'error': KHOA} if s.hong_cuoi else {'success': True}, 500 if s.hong_cuoi else 200)

    def do_POST(self):
        s = self.server
        b = self.rfile.read(int(self.headers['Content-Length']))
        if self.path.startswith('/video-upload/'):
            s.nhan = (b, {k.lower(): v for k, v in self.headers.items()}); return self.tra({'success': True})
        if self.path.endswith('/videos'):
            return self.nhan_dai(b)
        p = dict(urllib.parse.parse_qsl(b.decode())); s.goi.append(p)
        if p['upload_phase'] == 'start':
            return self.tra({'video_id': '7', 'upload_url': s.url_tai or f'{s.goc}/video-upload/7'})
        if s.hong_cuoi:
            return self.tra({'error': KHOA}, 500)
        self.tra({'success': True})


class Khung(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory(); self.addCleanup(self.d.cleanup)
        self.so = os.path.join(self.d.name, 'kho.json'); self.tep = os.path.join(self.d.name, 'a.mp4')
        with open(self.tep, 'wb') as f: f.write(PHIM)
        self.phim = {'ten': 'Thử', 'tag': 't', 'tep': 'a.mp4', 'sha256': hashlib.sha256(PHIM).hexdigest(),
                     'giay': 62.1, 'rong': 1080, 'cao': 1920, 'loi_dang': 'Lời có dấu 🩴 & =', 'trang_thai': 'cho_dang'}
        kho_phim.ghi({'GN-T01': self.phim}, self.so)

    def xem(self): return kho_phim.doc(self.so)['GN-T01']


class TestDang(Khung):
    def setUp(self):
        super().setUp()
        s = self.s = HTTPServer(('127.0.0.1', 0), FacebookGia)
        s.quyen, s.dung_khuc = {'access_token': KHOA}, False
        s.goc = f'http://127.0.0.1:{s.server_port}'
        s.ten, s.goi, s.lan, s.vs, s.hong_cuoi, s.url_tai, s.nhan = 'GaNa Toons', [], 0, 'ready', False, None, None
        threading.Thread(target=s.serve_forever, args=(0.02,), daemon=True).start()
        self.addCleanup(s.server_close); self.addCleanup(s.shutdown)
        self.page = fanpage.Fanpage('99', KHOA, s.goc, s.goc + '/video-upload/', cho=0, so_lan=4, may_video=s.goc)
        k = kho_phim.duyet(kho_phim.doc(self.so), 'GN-T01', 'test')
        kho_phim.ghi(kho_phim.cap_nhat(k, 'GN-T01', trang_thai='dang_dang'), self.so)

    def dang(self, mo=True): return fanpage.dang('GN-T01', self.tep, self.page, mo, self.so)

    def cong_khai(self): return [g for g in self.s.goi if g['upload_phase'] == 'finish']

    def test_dang_tron_ven(self):
        self.assertEqual(self.dang(), 'https://www.facebook.com/reel/7/')
        b, h = self.s.nhan
        self.assertEqual(b, PHIM); self.assertEqual(h['file_size'], str(len(PHIM)))
        self.assertEqual(h['authorization'], 'OAuth ' + KHOA)
        c = self.cong_khai()[0]
        self.assertEqual((c['description'], c['video_state']), (self.phim['loi_dang'], 'PUBLISHED'))
        self.assertEqual(self.xem()['trang_thai'], 'da_dang')

    def thanh_dai(self):
        k = kho_phim.cap_nhat(kho_phim.doc(self.so), 'GN-T01', kieu_fb='dai', giay=182.0, rong=1920, cao=1080, tieu_de_fb='MV dài')
        kho_phim.ghi(k, self.so)

    def test_dang_video_dai(self):
        self.thanh_dai()
        self.assertEqual(self.dang(), 'https://www.facebook.com/reel/7/')
        self.assertEqual(self.s.dai, PHIM)
        c = self.cong_khai()
        self.assertEqual([(x['title'], x['description'], x['published']) for x in c], [('MV dài', self.phim['loi_dang'], 'true')])
        self.assertEqual(self.xem()['trang_thai'], 'da_dang')

    def test_video_dai_dung_giua_chung_thi_khong_cong_khai(self):
        self.thanh_dai(); self.s.dung_khuc = True
        with self.assertRaises(fanpage.LoiDang): self.dang()
        self.assertEqual((self.cong_khai(), self.xem()['trang_thai']), ([], 'loi'))

    def test_video_dai_hong_buoc_cuoi_khong_tu_dang_lai(self):
        self.thanh_dai(); self.s.hong_cuoi = True
        with self.assertRaises(fanpage.ChuaRo) as e: self.dang()
        self.assertNotIn(KHOA, str(e.exception)); self.assertEqual(self.xem()['trang_thai'], 'can_xem')

    def test_video_dai_phai_ngang_va_tren_90_giay(self):
        k = kho_phim.duyet({'x': {**self.phim, 'kieu_fb': 'dai'}}, 'x', 'test')
        self.assertEqual(len(kho_phim.ly_do_chan(k['x'])), 2)

    def test_dang_lan_hai_bi_chan(self):
        self.dang()
        with self.assertRaises(fanpage.LoiDang): self.dang()
        self.assertEqual(len(self.cong_khai()), 1)

    def test_khoa_thi_khong_goi_facebook(self):
        with self.assertRaises(fanpage.LoiDang): self.dang(mo=False)
        self.assertEqual(self.s.goi, [])

    def test_sai_page_thi_dung(self):
        self.s.ten = 'An NN Bất Động Sản'
        with self.assertRaises(fanpage.LoiDang): self.dang()
        self.assertEqual((self.s.goi, self.xem()['trang_thai']), ([], 'loi'))

    def test_khong_dang_nham_toons_va_music(self):
        self.s.ten = 'GaNa Music'
        with self.assertRaises(fanpage.LoiDang): self.dang()
        self.assertEqual(self.s.goi, [])

    def kho_nhac(self):
        k = {**kho_phim.doc(self.so), 'GN-M01': {**self.xem(), 'trang_thai': 'dang_dang'}}
        kho_phim.ghi(k, self.so)

    def test_nhac_dang_len_music(self):
        self.kho_nhac(); self.s.ten = 'GaNa Music'; self.s.trang = [{'id': '99', 'name': 'GaNa Music'}]
        p = fanpage.Fanpage('', KHOA, self.s.goc, self.s.goc + '/video-upload/', cho=0, so_lan=4, ten=fanpage.TEN_MUSIC)
        self.assertEqual(fanpage.dang('GN-M01', self.tep, p, True, self.so), 'https://www.facebook.com/reel/7/')
        with self.assertRaises(fanpage.LoiDang): fanpage.dang('GN-T01', self.tep, p, True, self.so)
        self.assertEqual(len(self.cong_khai()), 1)

    def test_nhac_khong_len_toons(self):
        self.kho_nhac()
        with self.assertRaises(fanpage.LoiDang): fanpage.dang('GN-M01', self.tep, self.page, True, self.so)
        self.assertEqual(self.s.goi, [])

    def test_khoa_dang_tach_rieng(self):
        self.assertNotEqual(kho_phim.bien_mo_dang('GN-T01'), kho_phim.bien_mo_dang('GN-M01'))
        self.assertIn('GaNa Music', gui_duyet_phim.ban_phim('GN-M01')); self.assertIn('GaNa Toons', gui_duyet_phim.ban_phim('GN-T01'))

    def test_tim_page_music(self):
        p = fanpage.Fanpage('', KHOA, self.s.goc, ten=fanpage.TEN_MUSIC)
        self.s.trang = [{'id': '5', 'name': 'GaNa Toons'}]
        with self.assertRaises(fanpage.LoiDang): p.tim_page()
        self.s.trang += [{'id': '99', 'name': 'GaNa Music'}]; self.s.ten = 'GaNa Music'
        self.assertEqual((p.tim_page(), p.kiem_page()), ('99', 'GaNa Music'))

    def test_khoa_he_thong_doi_sang_khoa_page(self):
        self.page.khoa = 'khoa-he-thong'; self.dang()
        self.assertEqual(self.s.nhan[1]['authorization'], 'OAuth ' + KHOA)

    def test_khoa_khong_co_quyen(self):
        self.s.quyen = {}
        with self.assertRaises(fanpage.LoiDang): self.dang()
        self.assertEqual(self.s.goi, [])

    def test_tep_khac_ban_duyet(self):
        with open(self.tep, 'ab') as f: f.write(b'x')
        with self.assertRaises(fanpage.LoiDang): self.dang()
        self.assertEqual(self.s.goi, [])

    def test_dia_chi_tai_la_thi_khong_gui_khoa(self):
        self.s.url_tai = 'http://evil.example/x'
        with self.assertRaises(fanpage.LoiDang): self.dang()
        self.assertIsNone(self.s.nhan)

    def test_hong_buoc_cuoi_khong_tu_dang_lai_va_khong_lo_khoa(self):
        self.s.hong_cuoi = True
        with self.assertRaises(fanpage.ChuaRo) as e: self.dang()
        self.assertNotIn(KHOA, str(e.exception) + json.dumps(self.xem()))
        self.assertEqual(self.xem()['trang_thai'], 'can_xem')
        self.assertTrue(kho_phim.ly_do_chan(self.xem()))

    def test_facebook_xu_ly_loi(self):
        self.s.vs = 'error'
        with self.assertRaises(fanpage.ChuaRo): self.dang()


class TestChot(Khung):
    def test_chua_duyet_bi_chan(self):
        self.assertIn('An chưa bấm duyệt đúng bản phim này', kho_phim.ly_do_chan(self.phim))

    def test_doi_ban_phim_thi_mat_duyet(self):
        k = kho_phim.duyet({'x': self.phim}, 'x', 'test')
        self.assertEqual(kho_phim.ly_do_chan(k['x']), [])
        self.assertTrue(kho_phim.ly_do_chan({**k['x'], 'sha256': 'khac'}))

    def test_qua_90_giay(self):
        k = kho_phim.duyet({'x': {**self.phim, 'giay': 91}}, 'x', 'test')
        self.assertEqual(len(kho_phim.ly_do_chan(k['x'])), 1)

    def test_so_that_trong_kho_hop_le(self):
        goc = os.path.join(os.path.dirname(__file__), '..', kho_phim.DUONG_DAN)
        for ma, p in kho_phim.doc(goc).items():
            if p['trang_thai'] in ('chi_youtube', 'da_khoa'):   # MV dai khong len Reels; ban da khoa khong dang
                continue
            self.assertEqual(kho_phim.ly_do_chan({**p, 'trang_thai': 'cho_dang', 'duyet': {'sha256': p['sha256']}}), [], ma)


class TestTelegram(Khung):
    def setUp(self):
        super().setUp()
        self.cu = os.getcwd(); os.chdir(self.d.name); self.addCleanup(os.chdir, self.cu)
        os.makedirs('phim-ngan'); os.makedirs('_he-thong'); kho_phim.ghi({'GN-T01': self.phim})
        self.so = kho_phim.DUONG_DAN; self.tin, self.goi = [], []
        goc = duyet.tg, duyet.gui, duyet_phim.xu_ly
        def tra(): duyet.tg, duyet.gui, duyet_phim.xu_ly = goc
        self.addCleanup(tra)
        duyet.tg = self.tele; duyet.gui = self.tin.append
        duyet_phim.xu_ly = lambda l, g: goc[2](l, g, goi=lambda ma: self.goi.append(ma) or True)

    def tele(self, viec, **p):
        if viec == 'answerCallbackQuery': raise OSError('qua han')
        self.p = p
        return {'result': self.up}

    def nut(self, data, chat=111, i=5):
        return {'update_id': i, 'callback_query': {'id': '1', 'data': data, 'message': {'chat': {'id': chat}}}}

    def chu(self, t, chat=111, i=5):
        return {'update_id': i, 'message': {'chat': {'id': chat}, 'text': t, 'date': 0}}

    def chay(self, *up): self.up = up; duyet.main()

    def test_bam_nut_dang(self):
        self.chay(self.nut('dang:GN-T01'))
        self.assertIn('callback_query', self.p['allowed_updates'])
        self.assertEqual(self.goi, ['GN-T01']); self.assertEqual(self.xem()['duyet']['sha256'], self.phim['sha256'])
        self.assertEqual(open(duyet.MOC).read(), '5')

    def test_bam_lap_chi_goi_mot_lan(self):
        self.chay(*[self.nut('dang:GN-T01')] * 7)
        self.assertEqual(self.goi, ['GN-T01'])

    def test_duyet_nhac(self):
        kho_phim.ghi({'GN-M01': self.phim}); self.chay(self.nut('dang:GN-M01'))
        self.assertEqual(self.goi, ['GN-M01']); self.assertIn('GaNa Music', self.tin[-1])

    def test_go_chu_co_dau(self):
        self.chay(self.chu('Duyệt gn-t01')); self.assertEqual(self.goi, ['GN-T01'])

    def test_nguoi_la_khong_duyet_duoc(self):
        self.chay(self.nut('dang:GN-T01', 666), self.chu('duyet GN-T01', 666, 6))
        self.assertEqual((self.goi, self.tin), ([], [])); self.assertNotIn('duyet', self.xem())

    def test_bo_roi_duyet_lai(self):
        self.chay(self.nut('bo:GN-T01')); self.assertEqual(self.xem()['trang_thai'], 'khong_dat'); self.assertEqual(self.goi, [])
        self.chay(self.nut('dang:GN-T01', i=6)); self.assertEqual(self.xem()['trang_thai'], 'cho_dang')

    def test_da_dang_thi_khong_lam_lai(self):
        kho_phim.ghi({'GN-T01': {**self.phim, 'trang_thai': 'da_dang'}}); self.chay(self.nut('dang:GN-T01'))
        self.assertEqual(self.goi, [])

    def test_lenh_cu_van_chay(self):
        self.assertIsNone(duyet_phim.hieu('duyet TT-20261207', False)); self.assertIsNone(duyet_phim.hieu('duyet het', False))
        self.chay(self.chu('chuyện riêng')); self.assertNotIn('chuyện riêng', open(duyet.INBOX, encoding='utf-8').read())


if __name__ == '__main__':
    unittest.main()
