# Tiến độ MV Tết 2027 (cập nhật bởi Xưởng phim mỗi lượt; Giám đốc MMO báo An hằng ngày)
Phân bổ credit Flow An duyệt 17/12 (sửa 17:05): T1 45% · T2 45% · GNN-001 10% (18/12–05/01). Khung đã được An duyệt trước – xưởng tự QC ≥ 9/10 rồi làm Veo. Hạn QC xong: 10/01/2027.
Cổng: chưa có DUYET.md trong thư mục bài → không làm khung/Veo cho MV đó.

| MV | Nhạc An duyệt | Khung duyệt | Clip Veo xong | Đạt QC | Dựng | QC MV | Gửi An |
|---|---|---|---|---|---|---|---|
| T1 Chúc Tết Ông Bà (15 + 3 Shorts) | ✅ bản D (17/12) | 0/18 | 0/18 | 0/18 | – | – | – |
| T2 Múa Lân (16 + 3 Shorts) | ✅ bản A (17/12, lời chưa rõ → karaoke bắt buộc) | 0/19 | 0/19 | 0/19 | – | – | – |
| Outro chung | – | 0/1 | 0/1 | 0/1 | – | – | – |
| GNN-001 v5 (S16–S21 còn lại) | – | 21/21 | 15/21 | 15/21 | – | – | – |

## Lỗi & cách xử lý
- 17/12: An duyệt nhạc T1 + T2, đã có DUYET.md 2 bài. Flow hết credit hôm nay → khung đầu bắt đầu từ lượt sau 21:33 VN (ưu tiên: 1 khung mẫu trang phục Tết + khung Cảnh 1–2 mỗi MV).
- 17/12 17:05: An "tao duyệt hết làm đi" → tỷ lệ 45/45/10, bỏ chờ duyệt khung (xưởng tự QC, vẫn gửi lưới Telegram để An xem).
- 17/12 17:24: chạy dự phòng – thiếu lệnh (chưa có _he-thong/lenh-xuong.md). Chrome + Flow kết nối OK, Flow báo 0 credit (làm mới 21:33) → không làm khung/Veo, không dùng credit. Telegram: không có tin "dừng"/chê khung. Lượt sau 21:33: khung mẫu trang phục Tết → Cảnh 1–2 T1/T2.
- 17/12 18:24: chạy dự phòng – thiếu lệnh (vẫn chưa có _he-thong/lenh-xuong.md). Máy An kết nối OK; Telegram không có tin "dừng"/chê khung. Chưa tới giờ làm mới credit Flow (21:33) → không làm khung/Veo, 0 credit dùng. Lượt sau 21:33: khung mẫu trang phục Tết → Cảnh 1–2 T1/T2 (45/45/10).
- 17/12 19:23: chạy dự phòng – thiếu lệnh (vẫn chưa có _he-thong/lenh-xuong.md). Chrome + Flow kết nối OK, Flow báo "đã dùng hết tín dụng" (làm mới 21:33) → không làm khung/Veo, 0 credit dùng. Telegram: getUpdates lỗi 409 (bot đang có webhook – có thể n8n) → không đọc được tin "dừng"; KHÔNG tự xoá webhook. Giám đốc cần quyết cách xưởng đọc lệnh Telegram (đọc từ n8n/file log thay getUpdates). Lượt sau 21:33: khung mẫu trang phục Tết → Cảnh 1–2 T1/T2 (45/45/10).
- 17/12 20:05 (Giám đốc MMO): đã viết _he-thong/lenh-xuong.md + MV_FLOW_LICH.md cho T1, T2 (16 Veo/MV, cảnh 14 làm FFmpeg, Shorts từ clip 16:9 nền mờ → 0 Veo dọc). Bảng GNN-001 sửa 10/21 → 15/21 theo TAP/GNN-001_V5_LAM_LAI.md (S11–S15 đã xong). Telegram 409: xưởng đọc tin An qua Telegram Web trong Chrome (chỉ đọc), không xoá webhook.
- 17/12 20:23 (xưởng): có lệnh (hiệu lực đến 18/12 21:30). Trước 21:33 định làm việc 0 credit (khung M1/M2, tải GNN001 S01–S05) nhưng KHÔNG chạy được: Claude in Chrome báo 2 trình duyệt cùng kết nối ("Browser 1" 9d1dba87…, "Browser 2" 03583c4a…, đều Windows), chưa chọn cái nào; tool cấm xưởng tự chọn, phiên tự chạy không hỏi được An → 0 khung, 0 credit dùng. Cách xử lý: An tắt/gỡ extension Claude ở trình duyệt không dùng (Brave?) hoặc đặt tên rõ "Chrome An" để chỉ còn 1 trình duyệt kết nối. Telegram chưa đọc được lượt này (cần Chrome).
- 17/12 21:23 (xưởng): vẫn kẹt Chrome – Claude in Chrome báo 2 trình duyệt kết nối ("Browser 1" 9d1dba87…, "Browser 2" 03583c4a…), chưa chọn; xưởng không được tự chọn, phiên tự chạy không hỏi An được → 0 khung, 0 Veo, 0 credit; không tải được GNN001 S01–S05, không đọc được Telegram Web (coi như không có lệnh dừng). Lượt sau (22:23) gặp lại lỗi này thì credit ngày 18/12 (làm mới 21:33) chưa dùng, vẫn còn hạn đến 21:33 tối 18/12. Cần An: gỡ/tắt extension Claude ở trình duyệt không dùng (Brave?) để chỉ còn 1 Chrome kết nối, hoặc chọn sẵn trình duyệt trong 1 phiên có người.
