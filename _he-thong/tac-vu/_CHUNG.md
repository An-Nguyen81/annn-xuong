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

- KÊNH YOUTUBE NHẠC: tên "Ga Nu Na - Kids Songs" (@ganunakidssongs, https://www.youtube.com/channel/UCYJg2iwwtJUDg7FBgwVNyKQ). Nhân vật giữ nguyên (Tini, BoBo, Mây, Rô-bô Bíp); tiêu đề/mô tả/thumbnail dùng thương hiệu "Ga Nu Na". Kênh phim Xóm Cảnh Giác: chưa có kênh (An sẽ mở bằng tài khoản khác).
- MỖI SẢN PHẨM PHẢI CÓ youtube.json trong thư mục bài/tập (cạnh song.md hoặc thư mục XCG-T0N): danh sách [{"file": tên file mp4 đầu ra (vd TT-20261207_MV_EN.mp4), "title" ≤100 ký tự có từ khoá tìm kiếm + "| Ga Nu Na", "description" (2–3 đoạn, lời mời đăng ký, mốc thời gian chương, hashtag 3 cái, ghi rõ "Made with AI-assisted animation"), "tags" 15–25 từ khoá, "categoryId" "10" (nhạc) hoặc "1" (phim), "madeForKids": true, "lang": "en"/"vi", "thumbnail": tên file *_THUMB_16x9.jpg, "publishAt": giờ đăng gợi ý dạng ISO UTC (khung vàng thiếu nhi 17:00–19:00 giờ VN; Short thì 11:00–12:00)}]. Mục tiêu kiếm tiền YouTube: video dài 4–5 phút (tính giờ xem), Shorts kéo người đăng ký; tiêu đề/thumbnail tối ưu bấm xem.
