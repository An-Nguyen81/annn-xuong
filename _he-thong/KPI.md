# KPI sản xuất MMO (An chốt 07/12/2026)

- Mỗi ngày ra 1–2 sản phẩm HOÀN CHỈNH (video dựng xong, xem được), làm trước liên tục, cất kho chờ An có kênh.
  - Tini Town: 1 bài/ngày → nhạc EN + VI (ACE-Step) → MV 16:9 EN (+ VI nếu có) + Short dọc + thumbnail.
  - Xóm Cảnh Giác: mỗi tối đẩy 1 tập đi hết chặng có thể (kịch bản → code phim → dựng), mục tiêu ~1 tập/1–2 ngày.
- Mọi sản phẩm xong: tự gửi Telegram cho An + lưu GitHub Releases + 1 dòng ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KHO_SAN_PHAM.md (trạng thái "chưa đăng").
- Chưa có kênh: KHÔNG dừng sản xuất. Có kênh thì An gửi tên/link → hệ soạn bài đăng theo từng nền tảng; đăng vẫn chờ An duyệt (L3).
- Tự đánh giá Chủ nhật: đếm sản phẩm/ngày trong KHO_SAN_PHAM.md so với KPI, nêu khâu nghẽn.

## Chạy liên tục 24/7 (từ 07/12 chiều)
- Nhạc + phim KHÔNG theo giờ: `.github/workflows/day-chuyen.yml` 1 giờ/lần xem trạng thái thật và đẩy việc kế tiếp (scripts/day-chuyen.sh). Làn nhạc: viết bài → tạo nhạc → MV (tối đa 2 bài/ngày). Làn phim: đẩy tập kế tiếp khoảng 4 giờ/lần khi không có phim đang dựng.
- Nguồn nhạc (tao-nhac.yml), An chốt 07/12 chỉ dùng miễn phí: Hugging Face Space → tự chạy ACE-Step 1.5 trên máy Actions (CPU). fal.ai chỉ chạy nếu sau này có FAL_KEY.
- Máy AI chạy tác vụ: Gemini CLI miễn phí (GEMINI_API_KEY từ Google AI Studio, giới hạn lượt/ngày) → Gemini model nhẹ dự phòng. KHÔNG dùng hạn mức Claude (chỉ khi An đặt biến repo CHO_PHEP_CLAUDE=1).
- Vì quota miễn phí có hạn: mặc định 1 bài nhạc/ngày (biến BAI_MOI_NGAY), phim 12 giờ/lượt (GIO_GIUA_2_LUOT_PHIM); nghiên cứu đối thủ/chủ đề/trend chạy 2–3 lần/tuần.
- Việc nào lỗi: lượt sau tự thử lại / tác vụ tự đọc log sửa mã. Telegram báo lỗi kèm link.
- Phút Actions: việc nặng (dựng phim/MV, tạo nhạc) chuyển sang repo CÔNG KHAI An-Nguyen81/annn-xuong (phút miễn phí không giới hạn) khi An tạo xong.
