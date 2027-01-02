"""Chay: python -X utf8 -m unittest tests.test_binh_luan   (may chu gia lap, khong cham mang ngoai)"""
import json, os, sys, threading, unittest, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import binh_luan as b
from fanpage import Fanpage, LoiDang
from youtube_gana import YouTube

KHOA = 'KHOA-BI-MAT'


class May(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_POST(self):
        s = self.server
        s.nhan.append((self.path, self.rfile.read(int(self.headers['Content-Length'])), self.headers.get('Authorization')))
        self.send_response(s.ma); self.end_headers(); self.wfile.write(json.dumps(s.tra).encode())


class Thu(unittest.TestCase):
    def setUp(self):
        self.s = HTTPServer(('127.0.0.1', 0), May); self.s.nhan, self.s.ma, self.s.tra = [], 200, {'id': 'C1'}
        threading.Thread(target=self.s.serve_forever, daemon=True).start()
        self.addCleanup(self.s.server_close); self.addCleanup(self.s.shutdown)
        self.goc = f'http://127.0.0.1:{self.s.server_port}'
        self.kho = {'GN-T01': {'trang_thai': 'da_dang', 'link': 'https://www.facebook.com/reel/77/', 'youtube': {'trang_thai': 'da_dang', 'link': 'https://youtu.be/abc', 'tre_em': False}},
                    'GN-M01': {'trang_thai': 'da_dang', 'link': 'https://www.facebook.com/reel/88/', 'youtube': {'trang_thai': 'da_dang', 'link': 'https://youtu.be/xyz', 'tre_em': True}},
                    'GN-T05': {'trang_thai': 'cho_dang', 'youtube': {'trang_thai': 'cho_dang'}}}
        self.so = {m: {'cau': 'Ai từng vậy? 😂 & =', 'duyet': 'An'} for m in self.kho}

    def tao(self, ma, noi):
        if noi == 'fanpage':
            return Fanpage('1', KHOA, goc=self.goc)
        y = YouTube('UC1', 'cid', 'bm', 'rt', api=self.goc); y.ve = KHOA
        return y

    def chay(self, so=None, noi=b.NOI, tao=None):
        return b.gui(self.kho, b.giu_cho(self.kho, so or self.so, noi), noi, tao=tao or self.tao)

    def test_chi_lam_video_da_dang_va_bo_youtube_tre_em(self):
        self.assertEqual(b.can_lam(self.kho, self.so, b.NOI), [('GN-T01', 'fanpage'), ('GN-T01', 'youtube'), ('GN-M01', 'fanpage')])

    def test_chua_duyet_hoac_thieu_khoa_thi_khong_lam(self):
        self.assertEqual(b.can_lam(self.kho, {'GN-T01': {'cau': 'a'}}, b.NOI), [])
        self.assertEqual(b.can_lam(self.kho, self.so, []), [])

    def test_gui_dung_noi_dung_va_dung_video(self):
        so = self.chay()
        self.assertEqual(so['GN-T01']['youtube']['trang_thai'], 'da_dang')
        fb, yt = self.s.nhan[0], self.s.nhan[1]
        self.assertTrue(fb[0].endswith('/77/comments'))
        self.assertEqual(dict(urllib.parse.parse_qsl(fb[1].decode()))['message'], 'Ai từng vậy? 😂 & =')
        g = json.loads(yt[1])['snippet']
        self.assertEqual((g['videoId'], g['topLevelComment']['snippet']['textOriginal']), ('abc', 'Ai từng vậy? 😂 & ='))

    def test_chay_lai_khong_gui_trung(self):
        so = self.chay(); n = len(self.s.nhan); self.chay(so)
        self.assertEqual(len(self.s.nhan), n)

    def test_bi_tu_choi_thi_duoc_gui_lai_va_khong_lo_khoa(self):
        self.s.ma, self.s.tra = 403, {'error': KHOA}
        so = self.chay()
        self.assertEqual(so['GN-T01']['fanpage']['trang_thai'], 'loi'); self.assertNotIn(KHOA, json.dumps(so))
        self.assertIn(('GN-T01', 'fanpage'), b.can_lam(self.kho, so, b.NOI))

    def test_chua_ro_thi_khong_gui_lai(self):
        for ma, tra in ((500, {'error': KHOA}), (200, {})):
            self.s.ma, self.s.tra = ma, tra
            so = self.chay()
            self.assertEqual(so['GN-T01']['fanpage']['trang_thai'], 'can_xem'); self.assertNotIn(KHOA, json.dumps(so))
            self.assertEqual(b.can_lam(self.kho, so, b.NOI), [])

    def test_sai_kenh_thi_khong_gui(self):
        def sai(ma, noi): raise LoiDang('sai kênh')
        so = self.chay(tao=sai)
        self.assertEqual(self.s.nhan, []); self.assertEqual(so['GN-T01']['youtube']['trang_thai'], 'loi')

    def test_dang_gui_bi_ngat_thi_khong_tu_gui_lai(self):
        so = b.ghi_ket(self.so, 'GN-T01', 'fanpage', trang_thai='dang_gui')
        so = self.chay(so)
        self.assertEqual(so['GN-T01']['fanpage']['trang_thai'], 'can_xem')
        self.assertFalse([p for p, _, _ in self.s.nhan if '/77/' in p])


if __name__ == '__main__':
    unittest.main()
