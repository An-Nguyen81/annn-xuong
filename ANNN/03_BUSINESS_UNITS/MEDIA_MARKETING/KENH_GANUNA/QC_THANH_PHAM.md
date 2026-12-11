# GaNuNa – KIỂM TRA THÀNH PHẨM (QC) – bắt buộc trước khi gửi An duyệt
Thành phẩm chỉ được gửi khi QUA HẾT mục "Chặn". Mục "Cảnh báo" ghi vào báo cáo Telegram.

## A. Máy tự kiểm (script, chạy mỗi tập)
| # | Kiểm | Ngưỡng | Mức |
|---|---|---|---|
| A1 | Khung hình | 1920×1080 (16:9) cho tập dài/tổng hợp YouTube; 1080×1920 (9:16) cho bản 90s | Chặn |
| A2 | Độ dài | Tập YouTube 5–8 phút (16:9); bản Reels/TikTok/IG/X 75–90s (9:16), mỗi bản trọn 1 mạch; tổng hợp 20–30 phút | Chặn |
| A3 | Âm lượng | −14 LUFS ±1, đỉnh ≤ −1 dB, không có đoạn câm > 2s | Chặn |
| A4 | Khung đen/đứng hình | Không có đoạn đen > 0,5s (trừ chuyển cảnh chủ đích), không khung lặp > 1,5s | Chặn |
| A5 | Nhịp cắt | Trung bình 1,5–3s/cảnh (đo đổi cảnh) | Cảnh báo |
| A6 | Chữ trên hình | Chỉ câu tâm trạng + logo; đúng chính tả tiếng Việt (so với kịch bản) | Chặn |
| A7 | Nhân vật nhất quán | So khung có Na/Ga với ảnh chuẩn (mô hình nhìn ảnh chấm 1–10 "đúng nhân vật?") ≥ 8 | Chặn |
| A8 | Hook | Có hook 10s đầu tập gồm cảnh đỉnh của chính tập; 3s đầu có nhân vật chính + chuyển động rõ | Chặn |
| A9 | File | MP4 H.264 + AAC, < 200 MB, có ảnh bìa 9:16 và 16:9 | Chặn |

## B. Mắt người/AI xem lại (chấm 20 khung + nghe tiếng)
1. Tập dài đủ 3 hồi (mong muốn → 3 chặng leo thang + sự cố → giải quyết bằng tình anh em) và thông điệp rõ bằng hình? Mỗi chặng đủ 4 nhịp (quậy → Ga doạ → hiền với em → Na troll)? Hiểu được khi tắt tiếng?
2. Mỗi gag có nhân – quả rõ ràng, có cận mặt phản ứng?
3. Na, Ga đúng trang phục, đúng tỉ lệ cao thấp, không biến dạng tay/mặt (lỗi AI: 6 ngón, mặt méo, chữ lạ trên áo)?
4. Bối cảnh đúng Làng Ga Nu Na (mái ngói đỏ, ruộng, vườn, biển), không lẫn cảnh nước ngoài?
5. Tiếng động khớp hành động (té – "bụp", trượt – "vèo")?

## C. An toàn & chính sách (Chặn)
- Không bạo lực thật, không máu, không vũ khí thật; Ga chỉ doạ bằng mặt/dáng.
- Không cảnh trẻ em gặp nguy thật (đuối nước, điện, lửa, độ cao) mà không có người lớn/kết an toàn; không cổ vũ trẻ bắt chước hành vi nguy hiểm.
- Không chế giễu ngoại hình, khuyết tật, vùng miền.
- Không logo/thương hiệu/nhân vật/nhạc của người khác; nhạc tự làm (ACE-Step) hoặc thư viện có giấy phép.
- Bật nhãn "nội dung do AI tạo" khi đăng (Facebook, TikTok, YouTube).
- Không dùng ảnh thật của trẻ em; chỉ bản hoạt hình.

## D. Kết quả
Ghi `QC.md` cạnh thành phẩm: điểm từng mục, lỗi, khung lỗi (giây). Telegram: "QC ĐẠT / CẦN SỬA (lý do)". CẦN SỬA → hệ thống tự làm lại shot lỗi (tối đa 2 lần) rồi mới báo An.

## B. Kiểm tra mạch truyện bản dựng (bắt buộc, thêm 11/12/2026 sau QC GNN-001)
- Xuất lưới 3 khung (đầu/giữa/cuối) cho MỌI đoạn, đọc theo thứ tự kịch bản, trả lời: bối cảnh có nhảy vô lý không (sân nhà ↔ bãi biển ↔ đê)? giờ trong ngày có nhảy (trưa ↔ hoàng hôn) không? nhân vật có đúng mặt + đúng áo không?
- Đoạn nào sai bối cảnh / sai nhân vật / nhân vật lạ → CẮT phần sai (trim) hoặc BỎ cả đoạn, ghi vào lịch "LÀM LẠI: <lý do>". Không để rời rạc.
- Khung đầu của clip image-to-video thường là ảnh tham chiếu khác cảnh → cắt bỏ 1–3s đầu nếu còn ảnh cũ.
- Bản dài BẮT BUỘC có LỜI DẪN TIẾNG VIỆT (edge-tts vi-VN-HoaiMyNeural, workflow tts-ganuna.yml, file TAP/gnn0xx_loi_dan.json) + PHỤ ĐỀ TIẾNG VIỆT cháy hình (ASS, DejaVu Sans đậm, vàng viền đen, dưới giữa) khớp lời dẫn; tiếng gốc của clip hạ ~-7dB và nén theo lời dẫn (sidechain) để che tiếng nước ngoài nếu có.
- Bản 9:16 cắt từ bản dài đã có phụ đề.

## C. Thoại nhân vật (bắt buộc từ GNN-001 v4)
- KHÔNG dùng người dẫn chuyện. Mỗi tập có `TAP/gnn0xx_thoai.json` [{id, seg, at, who, text}], who ∈ Na/Ga/Bự/Tư.
- Chạy `tts-ganuna.yml` với `file=gnn0xx_thoai.json` → `TAP/audio_gnn0xx_thoai/`.
- Cắt lặng đầu/cuối mp3, xếp câu nối tiếp không đè nhau; cảnh thiếu thời lượng thì giữ khung cuối.
- Phụ đề: "Tên: lời", tên có màu theo nhân vật. Âm gốc 0.4, ducking theo thoại, loudnorm -16.
- QC: lưới khung ở thời điểm từng câu thoại — đúng người nói đang ở trong hình.
- Chuyển file về máy: đóng gói tar rồi split (file mp4 split thẳng bị hỏng khi commit), kiểm MD5.
