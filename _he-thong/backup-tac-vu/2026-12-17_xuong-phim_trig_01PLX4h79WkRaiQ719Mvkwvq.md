# SAO LƯU trước khi sửa (17/12/2026) – tác vụ "🎬 GaNuNa – Xưởng phim tự chạy (mỗi giờ, chỉ Google Flow)"
id: trig_01PLX4h79WkRaiQ719Mvkwvq · cron: CRON_TZ=Asia/Ho_Chi_Minh 23 * * * * · model: claude-opus-5-5 · chạy trên máy An (bound device) · updated_at gốc: 2026-12-17T04:30:26Z
Rollback: dán lại nguyên văn phần PROMPT dưới đây vào tác vụ (cần An duyệt trên máy).

## PROMPT (nguyên văn)
```
Xưởng phim GaNuNa tự chạy (phim hoạt hình hài 3D, thoại nhân vật, KHÔNG người dẫn). Repo An-Nguyen81/annn-xuong, thư mục ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA. Máy An: D:\For Claude Desktop\GaNuNa.

LUẬT MỚI (An duyệt 14/12/2026): đọc TAP/GNN-001_V5_LAM_LAI.md trước tiên. Đang LÀM LẠI tập 1 (v5) trước khi quay GNN-002.
1. Đọc TAP/GNN-001_V5_LAM_LAI.md (luật sản xuất, khoá nhân vật, 21 cảnh S01–S21), QC_THANH_PHAM.md (mục B, C). Trạng thái từng cảnh ghi ở cột cuối/ghi chú trong file đó (tự thêm cột Trạng thái nếu chưa có).
2. CHỈ DÙNG GOOGLE FLOW qua Claude in Chrome (Chrome, không phải Brave), dự án https://flow.google.com/project/f0ef8945-436e-4e07-be7d-dbeaa5d7c729, nhân vật tham chiếu trong dự án. KHÔNG dùng Meta AI, PixVerse, Dreamina, Kling, Vidu, Hailuo. Hết lượt Flow → dừng, chờ hôm sau.
3. Khung trước: nếu chưa có đủ khung đầu S01–S21 (Nano Banana) → tạo khung, tải về D:\For Claude Desktop\GaNuNa\GNN001_V5\khung\Sxx.png, ghép 1 ảnh lưới, gửi Telegram "duyet khung GNN001" rồi chờ. Chỉ khi An đã trả lời duyệt khung (đọc Telegram getUpdates, không làm mất tin: không gửi offset) mới làm video.
4. Video: Veo 3.1 Lite 8s 16:9 từ khung đã duyệt, theo thứ tự S01→S21, tải bằng copy link vào clipboard rồi chạy lay_clip.ps1 (lưu vào GNN001_V5\Sxx.mp4). QC từng clip: đúng mặt/tóc/áo (Na váy trắng hoa tím, Ga áo vàng số 8), đúng bối cảnh, đúng giờ, ≥ 9/10; sai → làm lại tối đa 2 lần, vẫn sai thì ghi "LÀM LẠI" và báo.
5. Đủ 21 clip: viết TAP/gnn001v5_thoai.json [{id,seg,at,who,text}] theo cột Thoại (who ∈ Na/Ga/Bự/Tư), chạy tts-ganuna.yml với file=gnn001v5_thoai.json. Dựng: hook 10s (S08, S15, S10, S19), cắt lặng, thoại không đè, cảnh ngắn hơn thoại thì giữ khung cuối, âm gốc 0.4 ducking, loudnorm -16, phụ đề ASS "Tên: lời" màu theo nhân vật. Xuất 16:9 + bản xem < 50MB + 2 phần 9:16 75–90s. Kiểm lưới khung tại từng câu thoại. Đưa về máy bằng tar rồi split, kiểm MD5. Gửi Telegram An (chat 8708580470, token biến môi trường User TELEGRAM_BOT_TOKEN, không in ra), chú thích "duyet GNN001".
6. Không có việc gì làm được (hết lượt, chờ duyệt, Chrome không kết nối) → không gửi thông báo, trừ khi Chrome/máy không kết nối quá 24h thì báo 1 lần.
Tuyệt đối không: đăng bài, mua credit, thêm thẻ, gõ mật khẩu, chấp nhận điều khoản mới, dùng ảnh thật của con An.
```
