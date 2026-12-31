"""Chay: python -X utf8 -m unittest discover -s tests   (YouTube gia lap, khong cham mang ngoai)"""
import hashlib, json, os, sys, tempfile, threading, unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import duyet_phim, gui_duyet_phim, kho_phim, youtube_gana as yg

KHOA, PHIM = 'KHOA-BI-MAT', b'phim gia' * 1000
TOONS, MUSIC = yg.KENH['GN-T'][0], yg.KENH['GN-M'][0]


class YouTubeGia(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def tra(self, d, ma=200, **dau):
        b = json.dumps(d).encode()
        self.send_response(ma)
        for k, v in dau.items(): self.send_header(k, v)
        self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

    def than(self): return self.rfile.read(int(self.headers['Content-Length']))

    def do_GET(self): self.tra({'items': [{'id': self.server.kenh, 'snippet': {'title': 'GaNa'}}]})

    def do_POST(self):
        s, b = self.server, self.than()
        if self.path == '/token':
            return self.tra({'access_token': 'VE'}) if s.ve else self.tra({'error': KHOA}, 400)
        s.tt = json.loads(b); self.tra({}, Location=s.noi or s.goc + '/tai')

    def do_PUT(self):
        s = self.server; s.nhan.append(self.than())
        self.tra({'error': KHOA}, 500) if s.hong else self.tra({'id': 'V1', 'status': {'privacyStatus': s.che_do}})


class TestYouTube(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup)
        self.so, self.tep = os.path.join(d.name, 'k.json'), os.path.join(d.name, 'a.mp4')
        with open(self.tep, 'wb') as f: f.write(PHIM)
        self.phim = {'ten': 'Thử', 'tag': 't', 'tep': 'a.mp4', 'sha256': hashlib.sha256(PHIM).hexdigest(), 'giay': 60,
                     'rong': 1080, 'cao': 1920, 'loi_dang': 'x', 'trang_thai': 'da_dang',
                     'youtube': {'tieu_de': 'Tựa', 'mo_ta': 'Mô tả', 'the': [], 'danh_muc': 1, 'tre_em': False, 'trang_thai': 'cho_dang'}}
        kho_phim.ghi({'GN-T01': self.phim}, self.so)
        s = self.s = HTTPServer(('127.0.0.1', 0), YouTubeGia)
        s.goc = f'http://127.0.0.1:{s.server_port}'
        s.kenh, s.ve, s.noi, s.hong, s.che_do, s.nhan, s.tt = TOONS, True, None, False, 'public', [], None
        threading.Thread(target=s.serve_forever, args=(0.02,), daemon=True).start()
        self.addCleanup(s.server_close); self.addCleanup(s.shutdown)
        self.k = yg.YouTube(TOONS, 'id', 'bm', KHOA, s.goc, s.goc + '/token')
        self.tin, self.goi = [], []

    def yt(self): return kho_phim.doc(self.so)['GN-T01']['youtube']

    def giu_cho(self):
        k = yg.duyet(kho_phim.doc(self.so), 'GN-T01', 't')
        kho_phim.ghi(yg.cap_nhat(k, 'GN-T01', trang_thai='dang_dang'), self.so)

    def dang(self, mo=True): return yg.dang('GN-T01', self.tep, self.k, mo, self.so)

    def bam(self, nut='yt:GN-T01', goi=None):
        duyet_phim.xu_ly(duyet_phim.hieu(nut, True), self.tin.append, goi=lambda m: self.fail('goi nham Fanpage'),
                         duong_dan=self.so, goi_yt=goi or (lambda m: self.goi.append(m) or True))

    def chan(self, loai=yg.LoiDang):
        with self.assertRaises(loai) as e: self.dang()
        self.assertNotIn(KHOA, str(e.exception) + json.dumps(self.yt()))

    def test_tron_ven_va_khong_dang_lan_hai(self):
        self.giu_cho(); self.assertEqual(self.dang(), 'https://youtu.be/V1')
        self.assertEqual((self.s.nhan, self.yt()['trang_thai']), ([PHIM], 'da_dang'))
        self.assertEqual(self.s.tt['status'], {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': True})
        self.chan(); self.assertEqual(len(self.s.nhan), 1)

    def test_chua_giu_cho_hoac_dang_khoa(self):
        self.chan(); self.giu_cho()
        with self.assertRaises(yg.LoiDang): self.dang(mo=False)
        self.assertEqual(self.s.nhan, [])

    def test_sai_kenh(self):
        self.giu_cho(); self.s.kenh = MUSIC; self.chan()
        self.assertEqual((self.s.nhan, self.yt()['trang_thai']), ([], 'loi'))

    def test_khoa_hong(self):
        self.giu_cho(); self.s.ve = False; self.chan(); self.assertEqual(self.s.nhan, [])

    def test_tep_khac_ban_duyet(self):
        self.giu_cho()
        with open(self.tep, 'ab') as f: f.write(b'x')
        self.chan(); self.assertEqual(self.s.nhan, [])

    def test_noi_tai_la(self):
        self.giu_cho(); self.s.noi = 'http://evil.example/x'; self.chan(); self.assertEqual(self.s.nhan, [])

    def test_hong_khi_tai_thi_khong_tu_lam_lai(self):
        self.giu_cho(); self.s.hong = True; self.chan(yg.ChuaRo)
        self.assertEqual(self.yt()['trang_thai'], 'can_xem'); self.bam(); self.assertEqual(self.goi, [])

    def test_bi_ep_rieng_tu_thi_bao(self):
        self.giu_cho(); self.s.che_do = 'private'; self.chan(yg.ChuaRo); self.assertIn('V1', self.yt()['link'])

    def test_nut_bam_lap_chi_goi_mot_lan(self):
        self.bam(); self.bam(); self.assertEqual(self.goi, ['GN-T01'])
        self.assertEqual(yg.ly_do_chan(kho_phim.doc(self.so)['GN-T01']), []); self.assertIn('YouTube', self.tin[0])

    def test_goi_hong_thi_bam_lai_duoc(self):
        self.bam(goi=lambda m: False); self.assertIsNone(self.yt()['duyet'])
        self.bam(); self.assertEqual(self.goi, ['GN-T01'])

    def test_duyet_fanpage_khong_phai_duyet_youtube(self):
        k = kho_phim.duyet(kho_phim.doc(self.so), 'GN-T01', 't'); self.assertTrue(yg.ly_do_chan(k['GN-T01']))

    def test_chua_soan_phan_youtube(self):
        kho_phim.ghi({'GN-T01': {k: v for k, v in self.phim.items() if k != 'youtube'}}, self.so)
        self.bam(); self.assertEqual(self.goi, []); self.assertIn('chưa soạn', self.tin[0])

    def test_ban_phim(self):
        self.assertIn('yt:GN-T01', gui_duyet_phim.ban_phim('GN-T01', self.phim))
        self.assertNotIn('yt:', gui_duyet_phim.ban_phim('GN-T01', {}))
        self.assertEqual(duyet_phim.hieu('youtube gn-t01', False), ('yt', 'GN-T01'))

    def test_tin_duyet_hien_loi_youtube_va_khong_qua_dai(self):
        self.assertIn('Tựa', gui_duyet_phim.noi_dung('GN-T01', self.phim))
        dai = {**self.phim, 'youtube': {**self.phim['youtube'], 'mo_ta': 'm' * 3000}}
        self.assertLessEqual(len(gui_duyet_phim.noi_dung('GN-T01', dai)), gui_duyet_phim.CHU_THICH_MAX)

    def test_bo_thi_bo_ca_youtube(self):
        kho_phim.ghi({'GN-T01': {**self.phim, 'trang_thai': 'cho_dang'}}, self.so)
        self.bam('bo:GN-T01'); self.assertEqual(self.yt()['trang_thai'], 'khong_dat')


if __name__ == '__main__':
    unittest.main()
