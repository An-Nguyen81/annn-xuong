cap_nhat: 2026-12-17 20:05 VN | hieu_luc_den: 2026-12-18 21:30 VN
# LỆNH XƯỞNG – Giám đốc MMO viết, Xưởng phim chỉ làm đúng các dòng dưới đây rồi ghi sổ
Áp dụng cho lượt sau khi Flow làm mới credit 21:33 VN tối 17/12 (= ngày credit 18/12, ngày đầu của phân bổ Tết 45/45/10). Trước 21:33: chỉ làm dòng loại `anh`/`dung` không tốn credit Veo.
Luật credit: KENH_NHAC_THIEU_NHI/TET_2027.md mục 4, 4b (không chép, không đổi).

## a. Hạn mức credit còn được dùng (cộng dồn từ 18/12 − tổng cột credit flow-credit.csv; hiện csv = 0 dòng)
| Hạng mục | Phân bổ cộng dồn đến ngày credit 18/12 | Đã dùng | Còn được dùng |
|---|---|---|---|
| T1 (TT-20261217) | 22,5 | 0 | 22,5 |
| T2 (TT-20261217-2) | 22,5 | 0 | 22,5 |
| GNN001 | 5 | 0 | 5 (chưa đủ 1 clip = 10 → để dồn sang ngày credit 19/12) |
| OUTRO (chung) | lấy 5 từ T1 + 5 từ T2 | 0 | chưa làm lượt này |
Quy tắc làm tròn (giữ đúng tỷ lệ cộng dồn, không đổi tỷ lệ): 1 Veo = 10 credit. Cuối ngày credit còn ≥ 10 mà không hạng mục nào còn đủ 10 → làm 1 clip cho T1 (ghi_chu "vay ngay sau"); lượt lệnh sau Giám đốc trừ lại. Tối nay: T1 2–3 clip, T2 2 clip, GNN001 0 clip.

## b. Việc theo thứ tự (hang_muc | canh | loai | nguon | dieu_kien)
1. T1 | M1 khung mẫu Na áo dài đỏ + Ga áo dài xanh | anh | ORIGINAL/TT-20261217/MV_FLOW_LICH.md (KHOÁ + Bước 0) | tự QC ≥ 9/10
2. T1 | M2 khung mẫu ông nội + bà nội | anh | MV_FLOW_LICH T1 Bước 0 | QC ≥ 9/10; không giống người thật
3. T2 | M1 Na đội đầu lân giấy + Ga cầm trống | anh | ORIGINAL/TT-20261217-2/MV_FLOW_LICH.md | QC ≥ 9/10, thấy rõ mặt Na
4. T1 | C01–C04 khung | anh | MV_FLOW_LICH T1 (KHOÁ + cột prompt cảnh), tham chiếu M1/M2 | QC ≥ 9/10
5. T2 | C01–C04 khung | anh | MV_FLOW_LICH T2, tham chiếu M1 | QC ≥ 9/10
6. (gửi lưới M1+M2+C01–C04 của T1 và T2 lên Telegram "khung T1/T2 ngày 18/12" – để An xem, KHÔNG chờ)
7. T1 | C01 | veo | khung C01 + KHOÁ T1 + đuôi Veo | sau 21:33, khung đạt ≥ 9/10
8. T2 | C01 | veo | khung C01 + KHOÁ T2 + đuôi Veo | như trên
9. T1 | C02 | veo | khung C02 | như trên
10. T2 | C02 | veo | khung C02 | như trên
11. T1 | C03 (nếu khung C03 chưa đạt → C04) | veo | khung | còn ≥ 10 credit trong ngày (vay T1)
12. GNN001 | tải về S01–S05 từ Flow (mục Video) vào GNN001_V5 | dung | TAP/GNN-001_V5_LAM_LAI.md | 0 credit, không tạo lại

## c. CẤM làm
- Mọi bài/MV chưa có DUYET.md (chỉ T1, T2 có). Không tạo khung/Veo cho V2 hay T3.
- Cảnh giao cho FFmpeg/Blender/Real-ESRGAN: T1 C14 (cành đào), T2 C14 (đèn lồng), mọi chữ/logo/karaoke, nâng 1080p, **Shorts dọc** (làm từ clip 16:9 trên nền mờ – KHÔNG Veo 9:16).
- GNN-002, phim hài (KENH_HAI_KHONG_LOI), cảnh thử nghiệm Veo, Kaggle/HF Wan cho cảnh có nhân vật.
- Chưa có hạng mục nào An nhắn "dừng".
- Không xoá webhook Telegram, không mua credit, không đăng video.

## d. Làm lại
- Chưa có clip/khung QC không đạt. Quy định: tối đa 2 lần/cảnh; lần làm lại ghi lan_lam=2 và lý do vào ghi_chu.

## e. Ghi chú cho xưởng
- Ghi MỖI clip/ảnh 1 dòng `_he-thong/flow-credit.csv`: `ngay,gio_vn,hang_muc(T1|T2|GNN001|OUTRO),canh,loai,credit,clip(0/1),lan_lam,dat_qc(co/khong),ghi_chu`. Ngày = ngày credit (lượt sau 21:33 tối 17/12 ghi 2026-12-18).
- Cập nhật bảng + "Lỗi & cách xử lý" trong `_he-thong/tet-2027-tien-do.md` mỗi lượt.
- Mỗi lần "Tạo ảnh động" đổi mô hình sang **Veo 3.1 - Lite (720p, 10 tín dụng)** – dự án mặc định Omni 1.2 Flash 360p (lỗi 17/12).
- Tải 720p rơi vào Downloads dạng `<guid>.tmp` → đổi tên `T1_C01.mp4`, `T2_C01.mp4`… vào thư mục MV của bài; tải lại trang Flow giữa các lần tải.
- QC khung ≥ 9/10: đúng mặt/tóc Na–Ga như GNN-001, đúng trang phục (T1 áo dài; T2 đồ chuẩn), đúng bối cảnh sân Tết, nắng từ TRÁI, 5 ngón tay, không chữ/logo.
- Telegram getUpdates 409 (bot có webhook, có thể n8n của An): KHÔNG xoá webhook. Đọc tin "dừng T1/T2"/chê khung bằng cách mở Telegram Web trong Chrome, chỉ ĐỌC chat bot; không đọc được → coi như không có lệnh dừng và ghi vào "Lỗi & cách xử lý". Gửi ảnh lưới (sendPhoto) vẫn dùng được.
- GNN-001: sổ GNN-001_V5_LAM_LAI.md ghi S11–S15 đã xong → còn S16–S21 (6 clip), làm theo thứ tự khi GNN001 có ≥ 10 credit (từ ngày credit 19/12).
