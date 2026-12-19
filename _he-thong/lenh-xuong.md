cap_nhat: 2026-12-19 19:55 VN | hieu_luc_den: 2026-12-20 13:41 VN (riêng mục 0 là quyết định của An: giữ hiệu lực tới khi T1 đủ clip)
# LỆNH XƯỞNG – Giám đốc MMO viết, Xưởng phim chỉ làm đúng các dòng dưới đây rồi ghi sổ
Luật credit: KENH_NHAC_THIEU_NHI/TET_2027.md mục 4, 4b + mục 0 dưới đây. Flow 0 credit, làm mới 21:33. Lượt ảnh Nano Banana mở lại khoảng 10:11 ngày 20/12.

## 0. QUYẾT ĐỊNH CỦA AN (Giám đốc giữ mục này khi viết lệnh mới)
- **19/12 17:18 – phim tập 1 trước:** 50 credit tối 19/12 (21:33) làm phim GNN-001 S17 → S18 → S19 → S20 → S21. An nói khác lúc 21:30 thì theo An.
- **19/12 10:23 – "Dồn T1":** từ 21:33 ngày 20/12, 100% credit cho T1 tới khi T1 đủ clip. T2, GNN-001: 0 credit trong lúc đó. T1 đủ clip → quay về 45/45/10.
- **19/12 17:00 – phải bỏ logo phần mềm:** T1 C11, C12, C17 còn phải làm lại 1 lần bằng Wan hoặc Veo, chép đè đúng tên lên `clip-mv` (C06, C08, C09 đã thay xong). Không tẩy, không che logo. Danh sách máy đọc: `clip_logo` trong canh_mv.json.
- **19/12 08:55 – cảnh có clip đạt (Veo ≥ 9, Wan ≥ 8) là xong**, không làm lại (trừ 3 cảnh logo trên). Trước mỗi Veo: xem `clip-mv`, `clip-phim`, `mv-wan`; có clip đạt thì bỏ qua.
- **19/12 17:10 – nhạc T1 làm lại bản V3** (3 phút 20). An chọn xong mới dựng bản cuối; máy đang khoá tự dựng T1 bằng tệp CHO_NHAC.md.
- **Chữ "Veo" và dấu sao ✦ góc phải dưới** có sẵn trên clip Flow: đang chờ An quyết (viec/cho-an-duyet.md). Chưa có lệnh thì làm Veo bình thường, KHÔNG làm lại clip cũ vì 2 dấu này.
- **Thương hiệu là GaNa, không còn "Nu"** (_he-thong/THUONG_HIEU.md).
- **Tối 19/12 phiên trực tiếp với An tự bấm 5 Veo lúc 21:34.** Xưởng PC (21:43) và máy ảo KHÔNG bấm Veo trước 22:15. Sau 22:15 còn credit thì làm tiếp cảnh phim còn thiếu. Mỗi lúc chỉ 1 phiên bấm Flow.

## a. Hạn mức credit (cộng dồn từ 18/12, trừ cột credit flow-credit.csv; OUTRO chia đôi T1/T2)
| Hạng mục | Phân bổ tới trước 21:33 | Đã dùng | Còn | Đêm 19/12 | Đêm 20/12 |
|---|---|---|---|---|---|
| T1 | 45 | 45 | 0 | 0 | 50 |
| T2 | 45 | 45 | 0 | 0 | 0 |
| GNN001 | 10 | 10 | 0 | 50 | 0 |

## b. Việc theo thứ tự (hang_muc | canh | loai | nguon | dieu_kien)
1. GNN001 | S17, S18, S19, S20, S21 | veo | khung `clip-phim` gnn001/khung/ | sau 21:33 theo mục 0; QC ≥ 9/10 → đẩy `clip-phim` gnn001/S17.mp4…
2. GNN001 | trọn tập | dung | máy TỰ dựng trong ≤ 1 giờ sau khi đủ 21 clip, QC máy đạt thì tự gửi Telegram | không bấm tay, trừ khi quá 2 giờ chưa thấy
3. T1 | C12, C17 (C06, C08, C09 đã xong 19/12 19:52) | máy tự làm Wan (2–3 cảnh/ngày) | mv-hf-wan.yml | 0 credit; xem release `mv-wan`, đạt ≥ 8/10 và không logo → chép đè lên `clip-mv`
4. T1 | C21, C22, C23, C24, C25, C26 khung | anh | MV_FLOW_LICH T1 mục "CHUẨN BỊ V3" | từ khoảng 10:11 ngày 20/12, 0 credit; QC ≥ 9/10 → `clip-mv/khung/T1_C21.png`…
5. T2 | C12, C13, C15, C16, C17, C19 khung | anh | MV_FLOW_LICH T2 | sau dòng 4, khi còn lượt ảnh
6. T1 | C13 | veo | khung T1_C13 | sau 21:33 ngày 20/12; BẮT BUỘC Veo
7. T1 | C20, C16, C07, C11 | veo | khung cùng tên | sau dòng 6, đêm 20/12
8. T1 | cảnh logo Wan chưa làm đạt | veo | khung cùng tên | đêm 21/12
9. T2 | C05, C06, C08, C09, C11 | máy tự làm Wan (Kaggle) | khung đã có | 0 credit, tự chạy

## c. CẤM làm
- MV/bài chưa có DUYET.md. Đổi nhạc chỉ khi An chọn. Veo cho C21–C26 trước khi T1 đủ 7 cảnh đang thiếu và An chọn V3.
- Bỏ tệp CHO_NHAC.md khi An chưa chọn nhạc. Veo cho T1 C14, T2 C14, Shorts dọc.
- **dung-mv-3d.yml** (nhân vật hình khối). GNN-002, phim hài, cảnh thử nghiệm Veo.
- Đăng video, mua credit, đăng ký gói công cụ, xoá/che logo, lách bộ lọc an toàn trẻ em. Dùng thêm bản miễn phí có logo (Dreamina, PixVerse…) cho cảnh thành phẩm.

## d. Làm lại
T1 C11, C12, C17: còn logo phần mềm (mục 0). Hình đạt, chỉ sai logo → giữ nguyên động tác, khung đầu cũ.

## e. Ghi chú cho xưởng
1. **Prompt Veo phim đêm nay** (dán KHOÁ NHÂN VẬT của GNN-001_V5_LAM_LAI.md trước):
   - S17: `The old ice cream seller takes one ice cream out of the blue box and hands it to the chubby boy in the first 3 seconds, the boy beams with joy; the bicycle stays still`
   - S18: `The chubby boy holds out the ice cream cone, the skinny boy scratches his head shyly, then takes the cone and smiles`
   - S19: `Na lifts the ice cream and playfully presses it onto Ga's nose and cheeks in the first 3 seconds, pink ice cream stays smeared on his face, she giggles, he freezes with a funny surprised face`
   - S20: `Ga carries Na piggyback and walks slowly toward the camera along the grassy dyke at sunset, both smiling, a small kite far away in the sky`
   - S21: `Close-up, Na winks at the camera in the first second and gives a mischievous smile`
   - Đoạn dựng lấy từ giây 0: S17 6,2 s · S18 6,2 s · S19 6,6 s · S20 6,2 s · S21 3,5 s → động tác phải xong và hình còn sạch trong khoảng đó.
2. **Prompt Veo T1 đêm 20/12** (dán KHOÁ của T1 trước):
   - C13: `Na stands beside the small red drum, immediately raises one finger, then two, then three, counting to the beat while bouncing happily; she stays inside the frame`
   - C20: `Na and Ga hold hands and dance slowly around in a small circle, both stay fully visible, pink peach petals falling gently`
   - C16: `Grandpa and Grandma sit on bamboo chairs and start clapping their hands from the very first second, smiling warmly, gentle nods`
   - C07: `Ga keeps forearms crossed flat over his chest and bows politely to Grandma from the first second, NOT praying hands; Grandma laughs warmly`
   - C11: `Ga gives a big thumbs up to the camera in the first second and keeps it up, grinning, small happy bounces`
3. Đuôi mọi prompt Veo: `the main gesture happens immediately in the first 3 seconds, all characters stay inside the frame`. Veo 3.1 - Lite 720p.
4. Đẩy clip/khung: thư mục D:\For Claude Desktop\GaNuNa\clipmv → `git pull`, chép, commit, push nhánh `clip-mv` (phim: `clip-phim`), không đẩy vào main. Chỉ đẩy clip đã QC đạt: đủ clip là máy tự dựng ngay.
5. QC khung: đúng áo dài + khăn (T1) · số 8 + còi trên áo Ga (T2, phim) · đúng số người · 5 ngón tay · khoanh tay chứ không chắp tay · câu đối không chữ.
6. Mỗi ảnh/clip 1 dòng flow-credit.csv. Kiểm con trỏ nằm trong ô nhập rồi mới gõ.
