import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
import hoc_viral as h


def v(i, view, sub=1000, ten='Bé rửa tay', kenh='A', mang='nhac_thieu_nhi'):
    return dict(id=i, view=view, sub=sub, tieu_de=ten, kenh=kenh, mang=mang, giay=100, view_ngay=7, url='u')


class HocViral(unittest.TestCase):
    def test_da_tang_theo_dot_gan_nhat(self):
        dot = [('2026-12-20', {'a': v('a', 100)}), ('2026-12-24', {'a': v('a', 500)}), ('2026-12-28', {'a': v('a', 900), 'b': v('b', 50)})]
        r = {x['id']: x for x in h.da_tang(dot)}
        assert r['a']['da_tang'] == 100 and not r['a']['moi']
        assert r['b']['da_tang'] == 7 and r['b']['moi']

    def test_view_giam_khong_am(self):
        assert h.da_tang([('2026-12-24', {'a': v('a', 500)}), ('2026-12-28', {'a': v('a', 400)})])[0]['da_tang'] == 0

    def test_chu_de_khop_nguyen_tu(self):
        assert h.chu_de('Lợn Ét Rửa Tay 🧼') == 'việc nhà, nếp sống'
        assert h.chu_de('Alo! 113 – 114') == 'nghề cứu hộ'
        assert h.chu_de('Bàn chân') == 'khác'          # "bà" không được khớp trong "bàn"

    def test_dong_dao_bo_bai_da_lam_uu_tien_dung_mua(self):
        b = lambda t, v, mua=(), da='': {'ten': t, 'view_trieu': v, 'mua': list(mua), 'da_lam': da, 'be_lam': '', 'quyen': ''}
        ds = [b('a', 50), b('tet', 10, (1, 12)), b('xong', 99, da='X'), b('b', 70), b('trung thu', 80, (9,))]
        self.assertEqual([x['ten'] for x in h.dong_dao(ds, 12)], ['tet', 'b', 'a'])

    def test_kenh_lon_bi_loai_va_nhieu_kenh_xep_truoc(self):
        a = {'x': v('x', 1), 'y': v('y', 1, ten='chú bộ đội', kenh='B'), 'z': v('z', 1, ten='chú bộ đội', kenh='C'), 'to': v('to', 1, sub=10**7, ten='quả gì')}
        b = {'x': v('x', 9_000_001), 'y': v('y', 401, ten='chú bộ đội', kenh='B'), 'z': v('z', 401, ten='chú bộ đội', kenh='C'), 'to': v('to', 10**9, sub=10**7, ten='quả gì')}
        k = h.bai_hoc([('2026-12-24', a), ('2026-12-28', b)])
        assert [c['ten'] for c in k['chu_de']] == ['chú bộ đội', 'việc nhà, nếp sống']
        assert k['so_kenh_nho'] == 3 and 'Đề bài' in h.viet_md(k)


if __name__ == '__main__':
    unittest.main()
