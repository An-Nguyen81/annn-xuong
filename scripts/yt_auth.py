"""CHẠY 1 LẦN TRÊN MÁY AN để cấp quyền tải video lên kênh Ga Nu Na – Kids Songs.
1) pip install google-auth-oauthlib
2) Đặt file client_secret.json (tải từ Google Cloud Console, loại 'Desktop app') cạnh file này.
3) python yt_auth.py        → kênh nhạc: đăng nhập, CHỌN KÊNH "Ga Nu Na - Kids Songs", bấm Cho phép.
   python yt_auth.py phim   → kênh phim: đăng nhập TÀI KHOẢN THỨ 2, chọn "Xóm Mình TV", bấm Cho phép (lưu YT_REFRESH_TOKEN_PHIM).
Script tự đặt 3 secret vào repo annn-xuong bằng gh (không in token ra màn hình).
"""
import json, subprocess, sys
PHIM = len(sys.argv) > 1 and sys.argv[1] == "phim"
from google_auth_oauthlib.flow import InstalledAppFlow

flow = InstalledAppFlow.from_client_secrets_file('client_secret.json', scopes=[
    'https://www.googleapis.com/auth/youtube.upload', 'https://www.googleapis.com/auth/youtube'])
cr = flow.run_local_server(port=0, prompt='consent', access_type='offline')
cs = json.load(open('client_secret.json'))
c = cs.get('installed') or cs.get('web')
for k, v in ((('YT_REFRESH_TOKEN_PHIM', cr.refresh_token),) if PHIM else (('YT_CLIENT_ID', c['client_id']), ('YT_CLIENT_SECRET', c['client_secret']), ('YT_REFRESH_TOKEN', cr.refresh_token))):
    subprocess.run(['gh', 'secret', 'set', k, '-R', 'An-Nguyen81/annn-xuong'], input=v.encode(), check=True)
    print('OK', k)
print('Xong. Xoá client_secret.json khỏi máy nếu không cần nữa.')
