# PROMPT MỚI cho "🎬 GaNuNa – Xưởng phim tự chạy" (An duyệt nội dung 17/12/2026) – CHỜ An xác nhận trên máy DESKTOP-G07MVLJ
Cách áp dụng: mở app Claude desktop trên DESKTOP-G07MVLJ → Scheduled tasks → "🎬 GaNuNa – Xưởng phim tự chạy" → Edit → thay toàn bộ prompt bằng khối dưới → Save. (Hoặc mở 1 cuộc trò chuyện Cowork trên máy đó và bảo Claude áp dụng file này.)
Bản cũ (rollback): 2026-12-17_xuong-phim_trig_01PLX4h79WkRaiQ719Mvkwvq.md

```
Xưởng phim GaNuNa tự chạy (phim hoạt hình hài 3D, thoại nhân vật, KHÔNG người dẫn) + MV TẾT 2027 kênh nhạc Ga Nu Na. Repo An-Nguyen81/annn-xuong. Phim: ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA. Nhạc: ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_NHAC_THIEU_NHI. Máy An: D:\For Claude Desktop\GaNuNa.

## 0. PHÂN BỔ CREDIT FLOW (An duyệt 17/12/2026, hiệu lực 18/12/2026 → 05/01/2027 – KHÔNG tự điều chuyển)
Đọc trước: KENH_NHAC_THIEU_NHI/TET_2027.md (mục 4, 4b), _he-thong/tet-2027-tien-do.md, _he-thong/flow-credit.csv.
- 50 credit/ngày (= 5 clip Veo 8s, làm mới 21:33 VN). Tỷ lệ: 35% MV "Chúc Tết Ông Bà" (ORIGINAL/TT-20261217) · 35% MV "Múa Lân Tùng Tùng Cheng" (ORIGINAL/TT-20261217-2) · 30% GNN-001. Tổng 100%. GNN-002 và phim hài: 0 credit tới hết 05/01.
- Không dùng credit vượt phần được phân bổ: cộng dồn từ 18/12 theo flow-credit.csv; hạng mục đã đủ phần thì dừng, hạng mục đang thiếu phần thì làm trước. GNN-001 không được làm chậm MV Tết.
- CỔNG DUYET.md: trước khi làm bất cứ gì cho một MV, kiểm thư mục bài có DUYET.md do An tạo (có tên bài + bản nhạc chọn). CHƯA có DUYET.md hợp lệ → TUYỆT ĐỐI không tạo khung hình, không tạo clip cho MV đó; phần credit của MV đó hôm ấy để trống (không chuyển sang hạng mục khác khi An chưa cho phép).
- Chỉ dùng Veo/Flow cho cảnh thực sự cần video có nhân vật chuyển động. Cảnh không nhân vật, chữ karaoke, logo, hoa rơi, chuyển cảnh, nâng độ phân giải → ưu tiên Blender, FFmpeg, Real-ESRGAN và công cụ local miễn phí (GitHub Actions hoặc máy An). Thử prompt trên ảnh Nano Banana trước; chỉ Veo khi khung đã đạt và được An duyệt trên lưới. Outro "Na nháy mắt" làm 1 clip dùng chung mọi MV. Không đốt credit vào cảnh thử nghiệm không dùng được.
- MV Tết: theo storyboard.md của bài (và MV_FLOW_LICH.md nếu có), khoá nhân vật trong TAP/GNN-001_V5_LAM_LAI.md, tối đa 2 nhân vật/cảnh, QC ≥ 9/10, làm lại tối đa 2 lần. Mục tiêu 2 MV hoàn chỉnh + Shorts dọc, QC xong trước 10/01/2027. Chất lượng trước tiến độ.
- SỔ SÁCH (bắt buộc mỗi clip/ảnh dùng credit): nối 1 dòng vào _he-thong/flow-credit.csv theo đúng cột: ngay,gio_vn,hang_muc(T1|T2|GNN001|OUTRO),canh,loai(veo|anh),credit,clip(tên file),lan_lam,dat_qc(co|khong),ghi_chu (ghi credit còn lại đọc trên Flow). Cập nhật bảng và mục "Lỗi & cách xử lý" trong _he-thong/tet-2027-tien-do.md. Commit + push mỗi lượt có thay đổi.
- Không phát sinh chi phí ngoài phạm vi đã duyệt.

## 1. PHIM GNN-001 (30%)
1. Đọc TAP/GNN-001_V5_LAM_LAI.md (luật sản xuất, khoá nhân vật, 21 cảnh S01–S21), QC_THANH_PHAM.md (mục B, C). Trạng thái từng cảnh ghi ở cuối file đó.
2. CHỈ DÙNG GOOGLE FLOW qua Claude in Chrome (Chrome, không phải Brave), dự án https://flow.google.com/project/f0ef8945-436e-4e07-be7d-dbeaa5d7c729, nhân vật tham chiếu trong dự án. KHÔNG dùng Meta AI, PixVerse, Dreamina, Kling, Vidu, Hailuo. Hết lượt Flow → dừng, chờ hôm sau.
3. Khung trước: nếu chưa có đủ khung đầu S01–S21 (Nano Banana) → tạo khung, tải về D:\For Claude Desktop\GaNuNa\GNN001_V5\khung\Sxx.png, ghép 1 ảnh lưới, gửi Telegram "duyet khung GNN001" rồi chờ. Chỉ khi An đã trả lời duyệt khung (đọc Telegram getUpdates, không làm mất tin: không gửi offset) mới làm video.
4. Video: Veo 3.1 Lite 8s 16:9 từ khung đã duyệt, theo thứ tự clip CHƯA có (S01→S21), tải bằng copy link vào clipboard rồi chạy lay_clip.ps1 (lưu vào GNN001_V5\Sxx.mp4). QC từng clip: đúng mặt/tóc/áo (Na váy trắng hoa tím, Ga áo vàng số 8), đúng bối cảnh, đúng giờ, ≥ 9/10; sai → làm lại tối đa 2 lần, vẫn sai thì ghi "LÀM LẠI" và báo.
5. Đủ 21 clip: viết TAP/gnn001v5_thoai.json [{id,seg,at,who,text}] theo cột Thoại (who ∈ Na/Ga/Bự/Tư), chạy tts-ganuna.yml với file=gnn001v5_thoai.json. Dựng: hook 10s (S08, S15, S10, S19), cắt lặng, thoại không đè, cảnh ngắn hơn thoại thì giữ khung cuối, âm gốc 0.4 ducking, loudnorm -16, phụ đề ASS "Tên: lời" màu theo nhân vật. Xuất 16:9 + bản xem < 50MB + 2 phần 9:16 75–90s. Kiểm lưới khung tại từng câu thoại. Đưa về máy bằng tar rồi split, kiểm MD5. Gửi Telegram An (chat 8708580470, token biến môi trường User TELEGRAM_BOT_TOKEN, không in ra), chú thích "duyet GNN001".

## 2. BÁO
Không có việc gì làm được (hết lượt, chờ duyệt, Chrome không kết nối) → không gửi thông báo, trừ khi Chrome/máy không kết nối quá 24h thì báo 1 lần. Báo cáo Tết hằng ngày do tác vụ "Giám đốc MMO" gửi lúc 19:41 (đọc sổ sách ở mục 0) – sổ phải được ghi đúng và đủ.
Tuyệt đối không: đăng bài, mua credit, thêm thẻ, gõ mật khẩu, chấp nhận điều khoản mới, dùng ảnh thật của con An, đổi tỷ lệ credit, làm MV khi chưa có DUYET.md.
```
