#!/usr/bin/env python3
"""Cong nhac thu (An chot 28/12/2026): ban sai chu Whisper medium > 20% thi KHONG luu, KHONG gui.
  bao_nhac_thu.py loc <ra>  xoa mp3 khong dat trong <ra> (truoc khi luu repo)
  bao_nhac_thu.py           gui An toi da 3 ban dat cua lan thu RID; khong ban nao dat -> 1 dong chu. DRY=1: chi in."""
import datetime as dt, glob, json, os, subprocess, sys
CONG = .20
def git(*a): return subprocess.run(['git', *a], capture_output=True, text=True).stdout
def chon(kq):
    k = [x for x in kq if x.get('sai_chu_medium') is not None]
    k.sort(key=lambda x: x['sai_chu_medium'])
    return [x for x in k if x['sai_chu_medium'] <= CONG]
def loc(ra):
    """Giu ra/chon/*.mp3 dat cong; xoa ban khong dat, ban chua do duoc va cac ban nhap ra/*.mp3."""
    p = os.path.join(ra, 'so_do_cuoi.json')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as f: kq = json.load(f)
    else: kq = []
    giu = {x['file'] for x in chon(kq)}
    for f in glob.glob(os.path.join(ra, 'chon', '*.mp3')) + glob.glob(os.path.join(ra, '*.mp3')):
        if os.path.basename(os.path.dirname(f)) == 'chon' and os.path.basename(f) in giu: print('GIU', f)
        else: os.remove(f); print('BO', f)
def goi(pt, *a):
    if os.environ.get('DRY'): print(pt, a); return
    t = ''.join(os.environ['TOKEN'].split()); c = ''.join(os.environ['CHAT'].split())
    im = 'true' if not 6 <= (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).hour < 22 else 'false'
    subprocess.run(['curl', '-sS', '--retry', '3', '-F', f'chat_id={c}', '-F', f'disable_notification={im}', *a, f'https://api.telegram.org/bot{t}/{pt}', '-o', '/dev/null', '-w', pt + ' %{http_code}\n'])
def main():
    rid = os.environ['RID']; sha = git('log', '-1', '--format=%H', f'--grep=run {rid})').strip()
    if not sha:
        goi('sendMessage', '--form-string', 'text=Nhạc thử: lần tạo vừa rồi không ra bản nào. Giám đốc sẽ xem lỗi ở lượt kế.'); return
    f = [x for x in git('-c', 'core.quotepath=off', 'show', '--name-only', '--format=', sha).splitlines() if x.endswith('so_do_cuoi.json')]
    if not f: sys.exit('::error::khong co so_do_cuoi.json')
    d = os.path.dirname(f[0]); moi = {os.path.basename(x) for x in git('-c', 'core.quotepath=off', 'show', '--name-only', '--format=', sha).splitlines() if x.endswith('.mp3')}
    ds = chon([x for x in json.loads(git('show', f'{sha}:{f[0]}')) if x['file'] in moi])[:3]
    bai = d.split('ORIGINAL/')[-1].removesuffix('/audio')
    if not ds:
        goi('sendMessage', '--form-string', f'text=Nhạc thử {bai}: lượt này không bản nào đạt (máy nghe sai trên {CONG:.0%} số tiếng), nên không gửi và không lưu.'); return
    goi('sendMessage', '--form-string', f'text=🎵 Nhạc thử {bai}: {len(ds)} bản rõ chữ nhất đạt dưới đây. An nghe rồi nhắn tên bản chọn trong chat Claude. Chưa thay bản đã duyệt.')
    for x in ds:
        goi('sendAudio', '-F', f"audio=@{d}/{x['file']}", '--form-string', f"caption={x['file']} – máy nghe sai {x['sai_chu_medium']:.0%} số tiếng, dài {x.get('do_dai_s', '?')} s, hát vào ở giây {x.get('giong_vao_s', '?')}")
if __name__ == '__main__':
    if sys.argv[1:2] == ['loc']: loc(sys.argv[2])
    else: main()
