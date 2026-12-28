"""Cong nhac thu: ban sai chu > 20% khong luu, khong gui."""
import json, os, sys, tempfile, unittest
from unittest import mock
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import bao_nhac_thu as b


def ban(ten, sai): return {'file': ten, 'sai_chu_medium': sai}


class Cong(unittest.TestCase):
    def test_chon_chi_lay_ban_dat_va_xep_ro_nhat_truoc(self):
        kq = [ban('a', .33), ban('b', .20), ban('c', .16), ban('d', None), ban('e', .201)]
        self.assertEqual([x['file'] for x in b.chon(kq)], ['c', 'b'])

    def _loc(self, kq):
        with tempfile.TemporaryDirectory() as t:
            os.mkdir(os.path.join(t, 'chon'))
            for f in ('chon/dat.mp3', 'chon/hong.mp3', 'chon/chua_do.mp3', 'dat.mp3', 'nhap_1.mp3', 'log.txt'):
                open(os.path.join(t, f), 'w').close()
            if kq is not None:
                with open(os.path.join(t, 'so_do_cuoi.json'), 'w') as f: json.dump(kq, f)
            b.loc(t)
            return sorted(os.path.relpath(os.path.join(g, f), t).replace(os.sep, '/') for g, _, fs in os.walk(t) for f in fs)

    def test_loc_xoa_ban_hong_giu_ban_dat_va_so_do(self):
        self.assertEqual(self._loc([ban('dat.mp3', .1), ban('hong.mp3', .4)]), ['chon/dat.mp3', 'log.txt', 'so_do_cuoi.json'])

    def test_loc_khong_co_so_do_thi_khong_giu_mp3(self):
        self.assertEqual(self._loc(None), ['log.txt'])

    def _gui(self, kq, tep):
        def git(*a):
            if a[0] == 'log': return 'abc\n'
            if a[0] == 'show': return json.dumps(kq)
            return '\n'.join(['x/ORIGINAL/BAI/audio/so_do_cuoi.json'] + [f'x/ORIGINAL/BAI/audio/{t}' for t in tep])
        with mock.patch.object(b, 'git', git), mock.patch.object(b, 'goi') as goi, mock.patch.dict(os.environ, RID='1'):
            b.main()
        return goi.call_args_list

    def test_khong_ban_dat_chi_gui_mot_dong_chu(self):
        g = self._gui([ban('a.mp3', .33)], ['a.mp3'])
        self.assertEqual([c.args[0] for c in g], ['sendMessage'])
        self.assertIn('không bản nào đạt', g[0].args[2])

    def test_chi_gui_ban_dat_toi_da_ba(self):
        kq = [ban(f'{i}.mp3', i / 100) for i in (10, 11, 12, 13, 40)]
        g = self._gui(kq, [x['file'] for x in kq])
        self.assertEqual([c.args[0] for c in g], ['sendMessage'] + ['sendAudio'] * 3)


if __name__ == '__main__': unittest.main()
