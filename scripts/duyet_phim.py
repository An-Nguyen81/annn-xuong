"""Nut bam va lenh Telegram cho PHIM NGAN (GN-T..) va NHAC (GN-M..) GaNa. Duoc scripts/duyet.py goi moi vong nhip tim.
Nut: "dang:GN-T01" (Fanpage) | "yt:GN-T01" (YouTube) | "bo:GN-T01".  Go tay: "duyet GN-T01" | "youtube GN-T01" | "bo GN-T01".
"""
import os, re, subprocess
import kho_phim, youtube_gana

NUT_RE = re.compile(r'^(dang|bo|yt):(GN-[TM]\d+)$')
LENH_RE = re.compile(r'^/?(duyệt|duyet|đăng|dang|ok|bỏ|bo|youtube|yt)\s+(GN-[TM]\d+)\s*$', re.I)


def hieu(chu, la_nut):
    k = (NUT_RE if la_nut else LENH_RE).match((chu or '').strip())
    if not k:
        return None
    viec = {'bo': 'bo', 'bỏ': 'bo', 'yt': 'yt', 'youtube': 'yt'}.get(k.group(1).lower(), 'dang')
    return viec, k.group(2).upper()


def goi_dang(ma, luong='dang-fanpage.yml'):
    r = subprocess.run(['gh', 'workflow', 'run', luong, '-R', os.environ['GITHUB_REPOSITORY'],
                        '-f', f'ma={ma}'], check=False)
    return r.returncode == 0


def goi_youtube(ma):
    return goi_dang(ma, 'dang-youtube-gana.yml')


def xu_ly_youtube(ma, kho, gui, goi, duong_dan):
    """Duyet YouTube tach han Fanpage: moi noi mot nut, mot trang thai."""
    phim, yt = kho[ma], kho[ma].get('youtube')
    ten = f'{ma} "{phim["ten"]}"'
    if not yt:
        gui(f'⚠️ {ten}: chưa soạn tiêu đề và mô tả YouTube.'); return
    if yt.get('trang_thai') not in kho_phim.DANG_DUOC:
        gui(f'ℹ️ {ten}: YouTube đang ở trạng thái {yt.get("trang_thai")}, không làm lại. {yt.get("link") or ""}'.strip()); return
    if yt['trang_thai'] == 'cho_dang' and kho_phim.vua_duyet({'sha256': phim['sha256'], 'duyet': yt.get('duyet')}):
        return   # bam lap
    kho_phim.ghi(youtube_gana.duyet(kho, ma, 'Telegram'), duong_dan)
    if goi(ma):
        gui(f'✅ {ten}: đã nhận duyệt, đang chuyển sang bước đăng YouTube {kho_phim.ten_kenh(ma)}.'); return
    kho_phim.ghi(youtube_gana.cap_nhat(kho_phim.doc(duong_dan), ma, duyet=None), duong_dan)
    gui(f'⚠️ {ten}: chưa gọi được bước đăng YouTube. Bấm lại sau ít phút.')


def xu_ly(lenh, gui, goi=goi_dang, duong_dan=kho_phim.DUONG_DAN, goi_yt=goi_youtube):
    viec, ma = lenh
    kho = kho_phim.doc(duong_dan)
    if ma not in kho:
        gui(f'⚠️ Không có mã {ma} trong kho.'); return
    if viec == 'yt':
        xu_ly_youtube(ma, kho, gui, goi_yt, duong_dan); return
    phim = kho[ma]
    ten = f'{ma} "{phim["ten"]}"'
    if viec == 'bo' and phim['trang_thai'] == 'chi_youtube' and (phim.get('youtube') or {}).get('trang_thai') in kho_phim.DANG_DUOC:
        kho_phim.ghi(youtube_gana.cap_nhat(kho, ma, trang_thai='khong_dat', duyet=None), duong_dan)
        gui(f'🗑 {ten}: đã ghi KHÔNG đăng YouTube. Bro nhắn lý do cho Claude để sửa.'); return
    if phim['trang_thai'] not in kho_phim.DANG_DUOC + ('khong_dat',):
        gui(f'ℹ️ {ten} đang ở trạng thái {phim["trang_thai"]}, không làm lại. {phim.get("link") or ""}'.strip()); return
    if viec == 'bo':
        moi = kho_phim.cap_nhat(kho, ma, trang_thai='khong_dat', duyet=None)
        if (phim.get('youtube') or {}).get('trang_thai') in kho_phim.DANG_DUOC:
            moi = youtube_gana.cap_nhat(moi, ma, trang_thai='khong_dat', duyet=None)
        kho_phim.ghi(moi, duong_dan)
        gui(f'🗑 {ten}: đã ghi KHÔNG đăng. Bro nhắn lý do cho Claude để sửa.'); return
    if phim['trang_thai'] == 'cho_dang' and kho_phim.vua_duyet(phim):
        return   # bam lap: lenh dau da goi buoc dang
    mo_lai = kho_phim.cap_nhat(kho, ma, trang_thai='cho_dang') if phim['trang_thai'] == 'khong_dat' else kho
    kho_phim.ghi(kho_phim.duyet(mo_lai, ma, 'Telegram'), duong_dan)
    da_goi = goi(ma)
    if not da_goi:   # cho phep bam lai ngay
        kho_phim.ghi(kho_phim.cap_nhat(kho_phim.doc(duong_dan), ma, duyet=None), duong_dan)
    if da_goi:
        gui(f'✅ {ten}: đã nhận duyệt, đang chuyển sang bước đăng Fanpage {kho_phim.ten_kenh(ma)}.')
    else:
        gui(f'⚠️ {ten}: chưa gọi được bước đăng. Bấm lại sau ít phút.')
