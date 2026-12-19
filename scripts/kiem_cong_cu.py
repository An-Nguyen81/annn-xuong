#!/usr/bin/env python3
"""KIEM TU DONG chon_cong_cu.py trong thu muc tam (khong goi API, khong dung file that). Chay: python3 scripts/kiem_cong_cu.py"""
import csv, json, os, shutil, subprocess, sys, tempfile, unittest
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); os.makedirs(self.d + '/_he-thong'); os.makedirs(self.d + '/viec')
        shutil.copy(GOC + '/_he-thong/cong-cu.json', self.d + '/_he-thong/')
        self.flow = self.d + '/_he-thong/flow-credit.csv'
        open(self.flow, 'w').write('ngay,gio_vn,hang_muc,canh,loai,credit,clip,lan_lam,dat_qc,ghi_chu\n2026-12-18,22:00,T1,C01,veo,10,a/T1_C01.mp4,1,co,QC 9/10\n')
        self.phieu('')

    def tearDown(self):
        shutil.rmtree(self.d)

    def phieu(self, s):
        open(self.d + '/viec/cho-an-duyet.md', 'w').write(s)

    def quyen(self):
        f = self.d + '/_he-thong/cong-cu.json'; s = open(f).read().replace('chua-xac-minh', 'da-xac-minh'); open(f, 'w').write(s)

    def chay(self, lenh):
        return subprocess.run([sys.executable, GOC + '/scripts/chon_cong_cu.py'] + lenh.split(), env=dict(os.environ, XUONG_GOC=self.d), capture_output=True, text=True)

    def chon(self, x):
        r = self.chay('chon ' + x); self.assertEqual(r.returncode, 0, r.stderr); return json.loads(r.stdout)

    def test_veo_la_mac_dinh(self):
        self.assertEqual(self.chon('--loai video --hang-muc MOI --canh S01 --giay 8 --flow-con 50 --fl-con 99999')['chon'], 'flow-veo')

    def test_ffmpeg_giu_phan_dung(self):
        self.assertEqual(self.chon('--loai dung --hang-muc MOI --canh S01 --muc-dich thu')['chon'], 'ffmpeg')

    def test_da_duyet_thi_dung_lai(self):
        self.assertEqual(self.chon('--loai nhac --hang-muc T1 --canh ALL --da-duyet a.mp3')['chon'], 'dung-lai')

    def test_tet_bi_khoa(self):
        self.quyen(); self.phieu('- [x] 2026-12-19 | Flashloop | FL-0001 | hang_muc=T1 | canh=* | toi_da=9000\n')
        self.assertIsNone(self.chon('--loai video --hang-muc T1 --canh C13 --giay 8 --flow-con 0 --fl-con 9000 --duyet FL-0001')['chon'])

    def test_tet_mo_khi_an_ghi_dich_danh_canh(self):
        self.quyen(); self.phieu('- [x] 2026-12-19 | Flashloop | FL-0001 | hang_muc=T1 | canh=C13 | toi_da=2000\n')
        k = self.chon('--loai video --hang-muc T1 --canh C13 --giay 8 --flow-con 0 --fl-con 9000 --duyet FL-0001')
        self.assertEqual(k['chon'], 'flashloop-veo-3'); self.assertEqual(k['lenh_mcp']['tool'], 'flashloop_create_video')

    def test_chua_tich_la_chua_duyet(self):
        self.phieu('- [ ] 2026-12-19 | Flashloop | FL-0001 | hang_muc=TEST | canh=* | toi_da=9000\n')
        self.assertIsNone(self.chon('--loai anh --hang-muc TEST --canh A --muc-dich thu --tat flow-nano-banana --fl-con 9000 --duyet FL-0001')['chon'])

    def test_het_credit_va_chua_ro_quyen(self):
        p = '--loai anh --hang-muc TEST --canh A --tat flow-nano-banana --duyet FL-0001 '
        self.phieu('- [x] 2026-12-19 | Flashloop | FL-0001 | hang_muc=TEST | canh=* | toi_da=9000\n')
        self.assertIsNone(self.chon(p + '--muc-dich thu --fl-con 0')['chon'])
        self.assertIsNone(self.chon(p + '--muc-dich dang --fl-con 9000')['chon'])
        self.assertEqual(self.chon(p + '--muc-dich thu --fl-con 9000')['chon'], 'flashloop-muse-image-2')

    def test_chat_luong_do_duoc_moi_vuot_veo(self):
        self.quyen(); self.phieu('- [x] 2026-12-19 | Flashloop | FL-0001 | hang_muc=MOI | canh=* | toi_da=9000\n')
        p = '--loai video --hang-muc MOI --canh S02 --giay 8 --flow-con 50 --fl-con 9000 --uu-tien chat-luong --duyet FL-0001'
        self.assertEqual(self.chon(p)['chon'], 'flow-veo')
        self.assertEqual(self.chay('ghi --cong-cu flashloop-veo-3 --hang-muc MOI --canh S01 --credit 2000 --clip b.mp4 --qc 9.6 --duyet FL-0001').returncode, 0)
        self.assertEqual(self.chon(p)['chon'], 'flashloop-veo-3')

    def test_vuot_tran_phieu(self):
        self.phieu('- [x] 2026-12-19 | Flashloop | FL-0001 | hang_muc=TEST | canh=* | toi_da=300\n')
        p = 'ghi --cong-cu flashloop-muse-image-2 --hang-muc TEST --canh A --credit 200 --duyet FL-0001 --clip '
        self.assertEqual(self.chay(p + 'a1.png').returncode, 0)
        r = self.chay(p + 'a2.png'); self.assertEqual(r.returncode, 3)
        self.assertEqual(len(list(csv.DictReader(open(self.d + '/_he-thong/so-cong-cu.csv')))), 2)  # da tieu thi van phai vao so

    def test_khong_ghi_de_va_so_cu_nguyen(self):
        t = open(self.flow).read()
        self.assertNotEqual(self.chay('ghi --cong-cu flashloop-muse-image-2 --hang-muc TEST --canh A --credit 0 --clip a/T1_C01.mp4').returncode, 0)
        self.assertNotEqual(self.chay('ghi --cong-cu flow-veo --hang-muc TEST --canh A --credit 10').returncode, 0)
        self.assertEqual(open(self.flow).read(), t)

    def test_bi_chan_khong_tinh_chat_luong(self):
        self.chay('ghi --cong-cu flashloop-muse-image-2 --hang-muc TEST --canh A --credit 0 --ket-qua chan')
        self.assertNotIn('flashloop-muse-image-2', json.loads(self.chay('bao-cao').stdout))


if __name__ == '__main__':
    unittest.main()
