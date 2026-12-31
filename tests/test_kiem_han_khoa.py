import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / 'scripts'))
import fanpage, kiem_han_khoa as k


class Gia:
    goc, cid, bi_mat, khoa, xin_ve = 'https://x', 'a', 'b', 'KHOA-BI-MAT', 'https://y'
    def __init__(self, tra): self.tra = tra
    def _goi(self, yc, han=60): return self.tra


class T(unittest.TestCase):
    def test_facebook_vinh_vien(self):
        r = k.han_facebook(Gia({'data': {'type': 'SYSTEM_USER', 'expires_at': 0}}), 'KHOA-BI-MAT', 1000)
        self.assertIn('khoá không có ngày hết hạn', r); self.assertNotIn('KHOA-BI-MAT', r)
    def test_facebook_co_han(self):
        self.assertIn('khoá còn 60.0 ngày', k.han_facebook(Gia({'data': {'expires_at': 1000 + 60 * k.NGAY}}), 'x', 1000))
    def test_youtube_che_do_thu(self):
        yt = Gia(({'access_token': 'v', 'refresh_token_expires_in': 7 * k.NGAY}, {}))
        self.assertEqual(k.han_youtube(yt), 'khoá còn 7.0 ngày')
    def test_youtube_vinh_vien(self):
        self.assertEqual(k.han_youtube(Gia(({'access_token': 'v'}, {}))), 'khoá không có ngày hết hạn')


if __name__ == '__main__':
    unittest.main()
