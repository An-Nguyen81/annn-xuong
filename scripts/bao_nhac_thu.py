#!/usr/bin/env python3
"""Gui An toi da 3 ban nhac ro chu nhat cua 1 lan thu-giong-nhac (RID). Cong: sai chu Whisper medium <= 20%. DRY=1: chi in."""
import datetime as dt, json, os, subprocess, sys
CONG = .20
def git(*a): return subprocess.run(['git', *a], capture_output=True, text=True).stdout
def chon(kq):
    k = [x for x in kq if x.get('sai_chu_medium') is not None]
    k.sort(key=lambda x: x['sai_chu_medium']); dat = [x for x in k if x['sai_chu_medium'] <= CONG]
    return (dat[:3], True) if dat else (k[:2], False)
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
    kq = [x for x in json.loads(git('show', f'{sha}:{f[0]}')) if x['file'] in moi]
    ds, dat = chon(kq)
    if not ds: sys.exit('::error::khong co ban nao do duoc')
    bai = d.split('ORIGINAL/')[-1].removesuffix('/audio')
    goi('sendMessage', '--form-string', f'text=🎵 Nhạc thử {bai}: {len(ds)} bản rõ chữ nhất dưới đây' + ('.' if dat else ', nhưng CHƯA bản nào đạt mức sai chữ ≤ 20%.') + ' An nghe rồi nhắn tên bản chọn (K, L, M, N) trong chat Claude. Chưa thay bản đã duyệt.')
    for x in ds:
        goi('sendAudio', '-F', f"audio=@{d}/{x['file']}", '--form-string', f"caption={x['file']} – máy nghe sai {x['sai_chu_medium']:.0%} số tiếng, dài {x.get('do_dai_s', '?')} s, hát vào ở giây {x.get('giong_vao_s', '?')}")
if __name__ == '__main__': main()
