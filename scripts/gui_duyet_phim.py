#!/usr/bin/env python3
"""Gui mot tap phim ngan cho An kem nut Dang / Khong dang. Khong dang gi len Fanpage."""
import json, os, subprocess, sys, tempfile, urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fanpage, kho_phim

GIOI_HAN_TELE = 49_000_000
CHI_YOUTUBE = 'chi_youtube'
CHU_THICH_MAX = 1024   # gioi han chu thich video cua Telegram


def ban_phim(ma, phim=None):
    """Nut YouTube chi hien khi ma da soan phan youtube va con cho dang. MV dai (chi_youtube) khong co nut Fanpage."""
    kenh = kho_phim.ten_kenh(ma)
    hang = []
    if (phim or {}).get('trang_thai') != CHI_YOUTUBE:
        hang.append([{'text': f'📣 Đăng Fanpage {kenh}', 'callback_data': f'dang:{ma}'}])
    if ((phim or {}).get('youtube') or {}).get('trang_thai') in kho_phim.DANG_DUOC:
        hang.append([{'text': f'▶️ Đăng YouTube {kenh}', 'callback_data': f'yt:{ma}'}])
    hang.append([{'text': '🗑 Không đăng', 'callback_data': f'bo:{ma}'}])
    return json.dumps({'inline_keyboard': hang}, ensure_ascii=False)


def noi_dung(ma, phim):
    """An phai thay dung nhung gi se dang o tung noi truoc khi bam."""
    dau = f'{"🎵" if ma.startswith("GN-M") else "🎬"} {ma} "{phim["ten"]}" – {round(phim["giay"])} giây\n\n'
    if phim.get('trang_thai') != CHI_YOUTUBE:
        dau += f'📣 Fanpage:\n{phim["loi_dang"]}\n\n'
    cuoi = 'Bấm nút rồi chờ tối đa khoảng 5 phút, bot sẽ trả lời.'
    yt = phim.get('youtube') or {}
    if yt.get('trang_thai') in kho_phim.DANG_DUOC:
        dau += f'▶️ YouTube, tiêu đề:\n{yt["tieu_de"]}\n\nMô tả:\n{yt["mo_ta"]}\n\n'
    con = CHU_THICH_MAX - len(cuoi) * 2
    return (dau if len(dau) <= con else dau[:con - 3].rstrip() + '...\n\n') + cuoi


def goi_tele(token, viec, truong, video=None):
    ranh = 'ranhgioiphimgana'
    than = b''.join(f'--{ranh}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in truong.items())
    if video:
        with open(video, 'rb') as f:
            than += (f'--{ranh}\r\nContent-Disposition: form-data; name="video"; filename="phim.mp4"\r\n'
                     'Content-Type: video/mp4\r\n\r\n').encode() + f.read() + b'\r\n'
    than += f'--{ranh}--\r\n'.encode()
    yc = urllib.request.Request(f'https://api.telegram.org/bot{token}/{viec}', data=than,
                                headers={'Content-Type': f'multipart/form-data; boundary={ranh}'})
    with urllib.request.urlopen(yc, timeout=300) as r:
        return json.load(r)


def main(ma):
    phim = kho_phim.doc()[ma]
    token = os.environ['TELEGRAM_BOT_TOKEN'].strip()
    truong = {'chat_id': os.environ['TELEGRAM_CHAT_ID'].strip(), 'reply_markup': ban_phim(ma, phim)}
    if os.environ.get('KEM_VIDEO') != '1':
        r = goi_tele(token, 'sendMessage', {**truong, 'text': noi_dung(ma, phim)})
    else:
        with tempfile.TemporaryDirectory() as d:
            xem = phim.get('xem_truoc') or phim     # MV nang: gui ban nhe de xem, nut van dang ban goc
            subprocess.run(['gh', 'release', 'download', phim['tag'], '-p', xem['tep'], '-D', d], check=True)
            tep = os.path.join(d, xem['tep'])
            if fanpage.van_tay(tep) != xem['sha256']:
                sys.exit('Tệp trong kho khác bản đã ghi sổ')
            if os.path.getsize(tep) > GIOI_HAN_TELE:
                sys.exit('Phim quá 49 MB, Telegram không nhận')
            r = goi_tele(token, 'sendVideo', {**truong, 'caption': noi_dung(ma, phim), 'supports_streaming': 'true',
                                              'width': phim['rong'], 'height': phim['cao']}, tep)
    print('Telegram nhận:', r.get('ok'))


if __name__ == '__main__':
    try:
        main(sys.argv[1])
    except urllib.error.URLError as e:
        sys.exit(f'Telegram lỗi: {getattr(e, "code", "mạng")}')   # khong in dia chi vi co token
