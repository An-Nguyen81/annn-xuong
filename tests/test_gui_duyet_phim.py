"""MV dai chi dang YouTube: nut, loi nhan, ban xem truoc va nut Khong dang."""
import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import duyet_phim, gui_duyet_phim as g, kho_phim

YT = {'tieu_de': 'Tựa', 'mo_ta': 'Mô tả', 'the': [], 'danh_muc': 10, 'tre_em': True, 'trang_thai': 'cho_dang'}
MV = {'ten': 'Bài', 'tag': 't', 'tep': 'a.mp4', 'sha256': 'x', 'giay': 182, 'rong': 1920, 'cao': 1080, 'loi_dang': '', 'trang_thai': 'chi_youtube', 'youtube': YT}


def lenh(phim):
    return [h[0]['callback_data'] for h in json.loads(g.ban_phim('GN-M09', phim))['inline_keyboard']]


class Thu(unittest.TestCase):
    def test_mv_dai_khong_co_nut_fanpage(self):
        self.assertEqual(lenh(MV), ['yt:GN-M09', 'bo:GN-M09'])
        self.assertNotIn('Fanpage', g.noi_dung('GN-M09', MV))

    def test_phim_ngan_van_du_ba_nut(self):
        phim = {**MV, 'trang_thai': 'cho_dang', 'loi_dang': 'Chào'}
        self.assertEqual(lenh(phim), ['dang:GN-M09', 'yt:GN-M09', 'bo:GN-M09'])
        self.assertIn('Chào', g.noi_dung('GN-M09', phim))

    def test_khong_dang_chan_duoc_youtube(self):
        with tempfile.TemporaryDirectory() as d:
            p, tin, goi = os.path.join(d, 'k.json'), [], []
            with open(p, 'w', encoding='utf-8') as f:
                json.dump({'GN-M09': MV}, f)
            chay = lambda v: duyet_phim.xu_ly((v, 'GN-M09'), tin.append, lambda m: goi.append(m) or True, p, lambda m: goi.append(m) or True)
            chay('dang'); self.assertEqual(goi, [])
            chay('bo'); self.assertEqual(kho_phim.doc(p)['GN-M09']['youtube']['trang_thai'], 'khong_dat')
            chay('yt'); self.assertEqual(goi, [])


if __name__ == '__main__':
    unittest.main()
