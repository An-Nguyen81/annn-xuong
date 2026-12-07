# Luật chung – XƯỞNG MMO (repo CÔNG KHAI An-Nguyen81/annn-xuong)

- REPO NÀY CÔNG KHAI: ai cũng đọc được. TUYỆT ĐỐI không ghi key/token, thông tin khách hàng, BĐS, số điện thoại, email hay dữ liệu riêng của An vào đây. Chỉ nội dung 2 kênh MMO (nhạc thiếu nhi Tini Town, phim Xóm Cảnh Giác).
- Mày đang chạy trong GitHub Actions. Repo An-Nguyen81/annn-xuong ĐÃ checkout ở thư mục hiện tại (nhánh main). KHÔNG gọi add_repo, KHÔNG clone lại.
- KHÔNG tự git commit/push: workflow tự commit + push sau khi mày xong.
- Lấy ngày giờ VN bằng: TZ=Asia/Ho_Chi_Minh date '+%F %H:%M' (dùng cho <YYYY-MM-DD>).
- Đọc trước README.md và _he-thong/bai-hoc.md.
- Báo cáo ghi vào bao-cao/<loai>/<YYYY-MM-DD>.md → workflow TỰ gửi Telegram cho An. Báo cáo phải có KẾT QUẢ cụ thể (tên bài, link, số liệu, việc An cần làm), không báo chung chung.
- Ghi file .../hoathinh/RENDER → workflow TỰ kích hoạt dựng phim, phim xong TỰ gửi Telegram.
- Ghi file song_en.json / song_vi.json trong thư mục bài nhạc → workflow TỰ tạo bài hát bằng ACE-Step và gửi file nhạc qua Telegram.
- Việc cần An duyệt: "- [ ] <YYYY-MM-DD> | Nguồn <n> | <việc> | <chi tiết>" vào viec/cho-an-duyet.md. Nhật ký: 1 dòng logs/nhat-ky.md.
- GH_TOKEN có sẵn: được dùng `gh run list` / `gh run view` trong repo này để xem kết quả dựng phim/đăng bài.
- TUYỆT ĐỐI không dùng Windows-MCP/PowerShell, trình duyệt, computer use, ổ D:. Tiếng Việt, gọi "Bro", ngắn gọn, không hỏi lại.
- Không đăng mạng xã hội, không gửi tin cho ai khác, không tiêu tiền, không xoá file, không nhập key.

- Máy AI chạy tác vụ thường là Gemini CLI (miễn phí, có giới hạn lượt/ngày): "WebSearch" = công cụ google_web_search, "WebFetch" = web_fetch, Bash = run_shell_command. Làm gọn, đọc file theo nhóm, tránh lặp – hết lượt là tác vụ dừng giữa chừng.
