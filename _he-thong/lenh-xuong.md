cap_nhat: 2026-12-19 10:25 VN | hieu_luc_den: 2026-12-20 23:59 VN
# LỆNH XƯỞNG – Giám đốc MMO viết, Xưởng phim chỉ làm đúng các dòng dưới đây rồi ghi sổ
Luật credit: KENH_NHAC_THIEU_NHI/TET_2027.md mục 4, 4b. Flow còn 0 credit, làm mới 21:33 (ngày credit 19/12). Lượt ảnh Nano Banana làm mới khoảng 22:30.
**Mới:** khung đạt QC đẩy lên GitHub sẽ tự thành clip Wan 2.2 miễn phí (~1 phút/clip). Vì vậy dòng 1 làm TRƯỚC TIÊN.

## 0. ƯU TIÊN TUYỆT ĐỐI – An chốt 19/12 10:23: "Dồn T1" (phiên trực tiếp ghi; Giám đốc giữ mục này khi viết lệnh mới)
- **100% credit Flow từ lượt làm mới 21:33 ngày 19/12 dành cho T1 tới khi T1 đủ clip.** T2, GNN-001: 0 credit trong thời gian đó. T1 đủ clip → quay về 45/45/10. Mục này thay bảng a và mọi dòng trái với nó.
- **T1 còn thiếu 6 clip: C07, C11, C13, C15, C16, C20** (cập nhật 19/12 11:10; C06, C08, C09, C12, C17 đã xong bằng Dreamina, có trên `clip-mv`). Khung 6 cảnh này đã đủ ở `clip-mv/khung/`.
- **Wan (0 credit), chạy từ 19:50 khi HF mở lại quota:** C07, C11, C15. Clip ≥ 8/10 thì chép vào `clip-mv` (luật An 19/12 08:55).
- **Veo sau 21:33 tối 19/12 (tối đa 5 clip = 50 credit):** C13 → C20 → C16, rồi C07, C11 nếu Wan không đạt.
  - C16 lấy khung M2: ông bà bắt đầu vỗ tay ngay giây đầu. C20 lấy khung C19: hai bé nắm tay đi vòng tròn, cánh đào rơi.
- Trước mỗi lượt Veo: xem `clip-mv` và `mv-wan`, có clip đạt rồi thì bỏ qua.
- Đủ clip → dung-mv-flow.yml cho T1 bản trọn bài, QC, gửi An. Không đăng kênh khi An chưa duyệt. Trước khi dựng: BẢNG DỰNG T1 dòng D15 đổi "Từ giây" của C10 từ 3.1 thành 0 (xưởng phát hiện từ giây 5 hai bé buông tay).
- Mỗi lúc chỉ 1 phiên bấm Flow.
- **An chốt 19/12 11:16: "giữ logo"** → dùng 5 clip Dreamina (C06, C08, C09, C12, C17) trong bản dựng T1, KHÔNG làm lại, không tự xoá logo.
- **Tối 19/12: phiên trực tiếp với An tự bấm 5 Veo T1 trên lúc 21:34.** Xưởng PC (21:43) và máy ảo: KHÔNG bấm Veo trước 22:15; sau 22:15 nếu Flow vẫn còn credit và `clip-mv` chưa có các cảnh đó thì làm tiếp phần còn thiếu theo mục này.

## a. Hạn mức credit (phân bổ cộng dồn từ 18/12 trừ cột credit flow-credit.csv)
| Hạng mục | Cộng dồn 2 ngày (100) | Đã dùng | Còn từ 21:33 | Dùng theo lệnh này |
|---|---|---|---|---|
| T1 | 45 | 30 | 15 | 10 (C19) + 5 (nửa OUTRO) |
| T2 | 45 | 20 | 25 | 20 (C03, C05) + 5 (nửa OUTRO) |
| GNN001 | 10 | 0 | 10 | 10 (S16) |
| OUTRO | 5 của T1 + 5 của T2 | 0 | đã nằm trong T1, T2 | 10 |

## b. [CŨ – đã làm xong trưa 19/12, KHÔNG làm lại] Việc theo thứ tự (hang_muc | canh | loai | nguon | dieu_kien)
1. T1+T2 | đẩy khung đã đạt lên nhánh `clip-mv`, thư mục `khung/`: T1_C05, T1_C19, T2_C03 (từ C03b), T2_C05, T2_C06, OUTRO (.jpg) | tai | MV_T*/khung | 0 credit, không cần trình duyệt, cách làm ở e1
2. T2 | C03 | veo | khung C03b | sau 21:33
3. T1 | C19 | veo | khung C19 | sau 21:33
4. OUTRO | OUTRO | veo | khung OUTRO | sau 21:33
5. T2 | C05 | veo | khung C05 | sau 21:33
6. GNN001 | S16 | veo | khung S16 + TAP/GNN-001_V5_LAM_LAI.md | sau 21:33
7. T1+T2 | tải 4 clip dòng 2–5, QC, đẩy lên `clip-mv`, chạy dung-mv-flow.yml che_do=xem_truoc cho T1 và T2 | dung | e2 | đủ ≥ 4 đoạn liền thì gui_tg=1
8. T1 | C06 (lần 2), C07, C08 khung | anh | mục d + MV_FLOW_LICH T1, tham chiếu M1 + M2 | sau 22:30, QC ≥ 9/10
9. T2 | C04 (C04b), C07, C08 khung | anh | mục d + MV_FLOW_LICH T2, tham chiếu M1 | QC ≥ 9/10
10. T1 | C09, C10, C11 khung | anh | MV_FLOW_LICH T1 | QC ≥ 9/10
11. T2 | C09, C10, C11 khung | anh | MV_FLOW_LICH T2 | QC ≥ 9/10
12. T1+T2 | T1 C14 (cành đào), T2 C14 (đèn lồng) ảnh 16:9 | anh | đẩy `T1_C14.jpg`, `T2_C14.jpg` ở thư mục GỐC nhánh `clip-mv` | hết lượt ảnh thì để sang mai
Khung nào đạt ở dòng 8–11 thì đẩy ngay vào `clip-mv/khung/` như dòng 1.

## c. CẤM làm
- MV/bài chưa có DUYET.md; nhạc V2 và T3. Đổi nhạc chỉ khi An sửa DUYET.md.
- Đưa clip Wan (release `mv-wan`) vào bản dựng: DUYET.md còn cấm, chờ An trả lời. Làm clip thử thì được.
- **dung-mv-3d.yml** (vẽ nhân vật hình khối). Veo cho T1 C14, T2 C14, Shorts dọc.
- Veo cho T1 C04: đã có clip Wan 8,5/10, để dành credit tới khi An trả lời.
- GNN-002, phim hài, cảnh thử nghiệm Veo. Không xoá webhook Telegram, không mua credit, không đăng video.
- Chưa có hạng mục nào An nhắn "dừng" (theo sổ xưởng 13:24).

## d. Làm lại (tối đa 2 lần/cảnh, ghi lan_lam=2)
- **T1 C06:** Na phải khoanh tay. Thêm: `forearms crossed flat over the chest, each hand resting on the opposite upper arm, head bowed, NOT praying hands, NOT clasped hands`. Dùng cả cho C07, C10, C15.
- **T2 C04:** trống chân gỗ lệch với C02. Thêm: `Ga wears the SAME small red hand drum hanging from a red cord around his neck, NO drum stand; bold black number 8 clearly visible on his yellow tank top`.

## e. Ghi chú cho xưởng
1. **Đẩy khung/clip:** bản clone D:\For Claude Desktop\GaNuNa\clipmv → `git pull`, chép khung vào `khung\` với tên đúng mã cảnh, KHÔNG có chữ b (C03b → `T2_C03.jpg`), chép clip vào thư mục gốc (`T1_C19.mp4`), commit, push nhánh `clip-mv`. Không đẩy vào main. Xong thì chạy luôn: `gh api -X POST repos/An-Nguyen81/annn-xuong/actions/workflows/mv-hf-wan.yml/dispatches -f ref=main` (3 cảnh/lượt, kết quả tự gửi Telegram; không ngồi chờ).
2. **Dựng:** `gh api -X POST repos/An-Nguyen81/annn-xuong/actions/workflows/dung-mv-flow.yml/dispatches -f ref=main -f 'inputs[bai]=TT-20261217' -f 'inputs[ma]=T1' -f 'inputs[che_do]=xem_truoc' -f 'inputs[gui_tg]=0'` (T2: bai=TT-20261217-2, ma=T2). gui_tg=1 tối đa 1 lần/ngày/MV.
3. **QC khung, thiếu 1 mục là không đạt:** số 8 + còi trên áo Ga (T2) · khăn + áo dài đúng màu (T1) · trống đeo cổ · số người đúng storyboard · 5 ngón tay · không chữ.
4. **Hướng nắng: theo M1 (bóng ngả sang trái).** Giám đốc đã xem 5 clip: liền mạch, chấp nhận, KHÔNG làm lại. Đã sửa dòng KHOÁ trong 2 file MV_FLOW_LICH.
5. Động tác chính trong 4 giây đầu: thêm vào prompt Veo `the main gesture happens immediately in the first 3 seconds, all characters stay inside the frame`.
6. Mỗi ảnh/clip 1 dòng flow-credit.csv (sau 21:33 ghi ngày 2026-12-19). Nhớ đổi mô hình sang Veo 3.1 - Lite 720p. Tải từng clip, chờ 10 s mới tải clip kế tiếp.
7. Hết lượt Nano Banana 3 thì dừng, không đổi sang mô hình ảnh khác.
