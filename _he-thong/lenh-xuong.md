cap_nhat: 2026-12-18 11:57 VN | hieu_luc_den: 2026-12-18 21:41 VN
# LỆNH XƯỞNG – Giám đốc MMO viết, Xưởng phim chỉ làm đúng các dòng dưới đây rồi ghi sổ
Luật credit: KENH_NHAC_THIEU_NHI/TET_2027.md mục 4, 4b (không chép, không đổi). Flow hiện còn 0 credit, làm mới 21:33.
**Chiều nay chỉ làm việc 0 credit (dòng 1–8).** Veo (dòng 9–12) làm sau 21:33; lượt Giám đốc 19:41 sẽ viết lại lệnh trước giờ đó. Nếu 21:33 chưa có lệnh mới thì làm theo dòng 9–12.

## a. Hạn mức credit (cộng dồn từ 18/12 − tổng cột credit flow-credit.csv)
| Hạng mục | Phân bổ hết ngày credit 18/12 | Đã dùng | Còn đến 21:33 | Còn từ 21:33 (ngày credit 19/12, cộng dồn 100) |
|---|---|---|---|---|
| T1 | 22,5 | 30 | 0 (vay 7,5) | 15 |
| T2 | 22,5 | 20 | 2,5 | 25 |
| GNN001 | 5 | 0 | 5 (chưa đủ 1 clip) | 10 |
| OUTRO | lấy từ T1 + T2 | 0 | 0 | 10 = 5 của T1 + 5 của T2 (đã nằm trong 2 dòng trên) |
Ngày credit 19/12: T1 1 clip (10) + T2 2 clip (20) + OUTRO 1 (10 = T1 5 + T2 5) + GNN001 1 (10) = đủ 50, đúng phần, không vay.

## b. Việc theo thứ tự (hang_muc | canh | loai | nguon | dieu_kien)
1. T1+T2 | đẩy 5 clip đã đạt QC lên kho dựng: T1_C01, T1_C02, T1_C03, T2_C01, T2_C02 (.mp4) | dung | cách đẩy: mục e1 | 0 credit
2. T1+T2 | chạy dung-mv-flow.yml che_do=xem_truoc cho T1, T2 | dung | mục e2 | sau dòng 1; KHÔNG tự ghép trên máy An nữa
3. T2 | C03b khung: CHỈ Na đội lân nhún nhảy giữa sân, không có Ga | anh | MV_FLOW_LICH T2, tham chiếu M1 | làm lại, xem mục d
4. T1 | C19 khung (Na + Ga nắm tay nhún nhảy) | anh | MV_FLOW_LICH T1 "2 cảnh thêm", tham chiếu M1 | QC ≥ 9/10
5. T2 | C05, C06 khung | anh | MV_FLOW_LICH T2, tham chiếu M1 | QC ≥ 9/10
6. OUTRO | khung Na (váy trắng hoa tím) cận mặt, nháy mắt, vẫy tay | anh | MV_FLOW_LICH T2 mục OUTRO | QC ≥ 9/10
7. T1 | C05, C06, C07, C08 khung | anh | MV_FLOW_LICH T1, tham chiếu M1 + M2 | QC ≥ 9/10, đúng 2 nhân vật/cảnh
8. T2 | C04b khung (trống đeo cổ), rồi gửi Telegram 1 lưới "khung T1/T2 ngày 18/12 (2)" | anh | mục d | hết lượt ảnh Nano Banana thì để sang mai
9. T2 | C03 | veo | khung C03b | sau 21:33, khung ≥ 9/10
10. T1 | C19 | veo | khung C19 | sau 21:33; cần trước C04 vì đoạn D02 đang trống
11. T2 | C05, và OUTRO | veo | khung C05, khung OUTRO | sau 21:33
12. GNN001 | S16 | veo | khung S16 có sẵn + TAP/GNN-001_V5_LAM_LAI.md | sau 21:33

## c. CẤM làm
- MV/bài chưa có DUYET.md; nhạc V2 và T3.
- T1 C14 (cành đào), T2 C14 (đèn lồng): chỉ cần 1 ảnh, không Veo. Chữ, logo, karaoke, Shorts dọc, nâng 1080p: do GitHub Actions làm.
- **dung-mv-3d.yml**: file đó vẽ nhân vật hình khối, không được chạy.
- Clip Wan/Kaggle cho cảnh có nhân vật: DUYET.md đang cấm. Chờ An trả lời (viec/cho-an-duyet.md); chưa có trả lời thì không đưa vào bản dựng.
- GNN-002, phim hài, cảnh thử nghiệm Veo. Không xoá webhook Telegram, không mua credit, không đăng video.
- Chưa có hạng mục nào An nhắn "dừng" (theo sổ xưởng 11:25).

## d. Làm lại (tối đa 2 lần/cảnh, ghi lan_lam=2)
- **T2 C03**: áo Ga mất số 8, mất còi; cảnh này storyboard chỉ có Na. Prompt: KHOÁ T2 (bỏ phần mô tả Ga) + `only Na in the frame, full body, paper lion head on, both arms up, mid-bounce, brick yard, no other person`.
- **T2 C04** (khung, chưa tốn credit): trống chân gỗ lệch với C02. Thêm: `Ga wears the SAME small red hand drum hanging from a red cord around his neck, NO drum stand; bold black number 8 clearly visible on his yellow tank top`. Làm lại vẫn lỗi thì dùng khung C04 cũ.

## e. Ghi chú cho xưởng
1. **Đẩy clip:** tên đúng mẫu `T1_C01.mp4`, `T2_C03.mp4`, `OUTRO.mp4`, ảnh tĩnh `T1_C14.jpg`. Phiên cloud không được tạo release (lỗi 403) → dùng nhánh git `clip-mv`: `git clone --depth 1 --branch clip-mv https://github.com/An-Nguyen81/annn-xuong clipmv`, chép clip vào thư mục gốc, commit, push nhánh `clip-mv`. Không đẩy clip vào nhánh main. Clip T2 C02 kiểm MD5 sau khi đẩy.
2. **Dựng:** `gh api -X POST repos/An-Nguyen81/annn-xuong/actions/workflows/dung-mv-flow.yml/dispatches -f ref=main -f 'inputs[bai]=TT-20261217' -f 'inputs[ma]=T1' -f 'inputs[che_do]=xem_truoc' -f 'inputs[gui_tg]=0'` (T2: bai=TT-20261217-2, ma=T2). Kết quả ở release `mv-dung`. gui_tg=1 tối đa 1 lần/ngày/MV, và chỉ khi MV có ≥ 4 đoạn liền.
3. **QC khung, soát từng mục trước khi cho 9/10:** số 8 + còi trên áo Ga (T2) · khăn + áo dài đúng màu (T1) · trống đeo cổ · số người đúng storyboard · 5 ngón tay · không chữ · nắng từ TRÁI. Thiếu 1 mục → không đạt.
4. **Động tác chính trong 4 giây đầu** ở T1 C04, C05, C06, C08, C09, C10, C15 và T2 C05, C12 (đoạn dựng chỉ 3–4 s). Thêm vào prompt Veo: `the main gesture happens immediately in the first 3 seconds`.
5. Khoanh tay chào (T1 C06, C07, C10, C15): khung C02 trông giống khoanh tay đứng chơi. Thêm: `arms folded politely across the chest AND head and upper body bowing forward about 30 degrees, respectful Vietnamese greeting`.
6. Ảnh Nano Banana khoảng 20/ngày: làm đúng thứ tự trên, hết lượt thì dừng.
7. Mỗi ảnh/clip 1 dòng flow-credit.csv (ngày credit: trước 21:33 ghi 2026-12-18, sau 21:33 ghi 2026-12-19). Nhớ đổi mô hình sang Veo 3.1 - Lite 720p. Tải từng clip, chờ 10 s mới tải clip kế tiếp.
8. GNN001 khi dựng: S01 chỉ dùng ~2 s đầu (giữa clip mờ chuyển cảnh). File lạc `Boy_beating_drum…mp4` = T2 C02, để nguyên.
