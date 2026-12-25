cap_nhat: 2026-12-25 11:55 VN | hieu_luc_den: 2026-12-25 21:41 VN (mục 0 là quyết định của An, giữ tới khi An đổi)
# LỆNH XƯỞNG – Giám đốc MMO viết, Xưởng phim chỉ làm đúng các dòng dưới đây rồi ghi sổ
Luật credit: KENH_NHAC_THIEU_NHI/TET_2027.md mục 4, 4b + mục 0 dưới đây. Flow làm mới 21:33. **Xưởng PC 20–25/12 không chạy được vì Claude in Chrome chưa kết nối** (sổ 24/12 11:45; máy ảo: không có trình duyệt Linux) → An mở Chrome có tiện ích Claude là chạy lại.

## 0. QUYẾT ĐỊNH CỦA AN (Giám đốc giữ mục này khi viết lệnh mới)
- **19/12 17:18 – phim tập 1 trước:** ĐÃ XONG 19/12 22:05 (S17–S21, 21/21 clip, máy đã dựng).
- **19/12 10:23 – "Dồn T1":** từ 21:33 ngày 20/12, 100% credit cho T1 tới khi T1 đủ clip. T2, GNN-001: 0 credit trong lúc đó. T1 đủ clip → quay về 45/45/10.
- **19/12 17:00 – phải bỏ logo phần mềm:** ĐÃ XONG 24/12 (C11, C12, C17 thay bằng Wan). Không tẩy, không che logo.
- **19/12 08:55 – cảnh có clip đạt (Veo ≥ 9, Wan ≥ 8) là xong**, không làm lại (trừ 3 cảnh logo trên). Trước mỗi Veo: xem `clip-mv`, `clip-phim`, `mv-wan`; có clip đạt thì bỏ qua.
- **19/12 17:10 – nhạc T1 làm lại bản V3** (3 phút 20). An chọn xong mới dựng bản cuối; máy đang khoá tự dựng T1 bằng tệp CHO_NHAC.md.
- **Chữ "Veo" và dấu sao ✦ góc phải dưới** có sẵn trên clip Flow: đang chờ An quyết (viec/cho-an-duyet.md). Chưa có lệnh thì làm Veo bình thường, KHÔNG làm lại clip cũ vì 2 dấu này.
- **Thương hiệu là GaNa, không còn "Nu"** (_he-thong/THUONG_HIEU.md).
- Mỗi lúc chỉ 1 phiên bấm Flow.

## a. Hạn mức credit (cộng dồn 18/12 → 25/12 = 400; trừ cột credit flow-credit.csv; OUTRO chia đôi T1/T2)
| Hạng mục | Phân bổ cộng dồn (45/45/10) | Đã dùng | Còn trên sổ | Đêm 24/12 + ngày 25/12 (50/ngày) |
|---|---|---|---|---|
| T1 | 180 | 45 | 135 | 10 (C13 – xong là T1 đủ clip bản D → hết "Dồn T1") — đêm 25/12 |
| T2 | 180 | 45 | 135 | 40 (C07, C10, rồi C13/C16 nếu khung đạt) — đêm 25/12 |
| GNN001 | 40 | 60 | −20 (An cho dồn phim 19/12) | 0 – tập 1 đã đủ 21/21 |
Credit Flow không cộng dồn thật: 20–24/12 bỏ trống ≈ 250 credit vì xưởng không chạy.

## b. Việc theo thứ tự (hang_muc | canh | loai | nguon | dieu_kien)
1. HE THONG | kết nối | tai | Claude in Chrome | đầu ca kiểm `list_connected_browsers`; rỗng → ghi sổ 1 dòng, dừng ca, không thử lại liên tục
2. T2 | C12, C15, C13, C16, C17 khung (C19 XONG 25/12 – FLUX.2 klein, 9/10, `clip-mv/khung/T2_C19.png`) | anh | Gemini app (0 credit), MV_FLOW_LICH T2 + khung gốc `clip-mv/khung/T2_C04.png` (đủ Na + Ga) | QC ≥ 9/10 → `clip-mv/khung/T2_C12.png`… (C12, C15 máy cũng đang thử; ai đạt trước dùng bản đó)
3. T1 | C13 | veo | `clip-mv/khung/T1_C13.png` | sau 21:33; QC ≥ 9 → `clip-mv/T1_C13.mp4`
4. T2 | C07, C10 | veo | khung cùng tên trên `clip-mv/khung` | sau dòng 3
5. T2 | C13, C16 | veo | khung dòng 2 (đạt ≥ 9) | sau dòng 4, còn credit
6. T1 | C22, C23, C24, C25, C26 khung (C21 khó: bỏ, dùng C16 + C19) | anh | MV_FLOW_LICH T1 "CHUẨN BỊ V3", khung gốc T1_C16 (ông bà) + T1_C20 (Na Ga) | sau dòng 2, còn lượt ảnh; KHÔNG Veo các cảnh này
7. T2 | C09 | XONG 24/12 (Wan lần 2, QC 8, `clip-mv/T2_C09.mp4`) | – | không làm
8. MÁY | khung 0 credit | anh | hf_khung.py (FLUX.2 klein đứng đầu từ 25/12) → release `mv-khung-hf` | 24/12 ra C15, C19; C12 bị bộ lọc → đổi prompt; Giám đốc chấm, xưởng KHÔNG chép từ đây
9. MÁY | T2 C19 clip | dung | mv-hf-wan (Wan 2.2 HF, 0 credit) | khung đã có → tự làm; Giám đốc chấm ≥ 8

## c. CẤM làm
- MV/bài chưa có DUYET.md. Đổi nhạc chỉ khi An chọn. Bỏ tệp CHO_NHAC.md khi An chưa chọn nhạc V3.
- Veo cho T1 C21–C26 trước khi An chọn V3. Veo cho T1 C14, T2 C14, Shorts dọc. Veo lại cảnh đã có clip trên `clip-mv` (T1 17/18, T2 C01–C06, C08, C09, C11). Veo T2 C19 (đường Wan đang làm).
- **dung-mv-3d.yml** (nhân vật hình khối). GNN-002, phim hài, cảnh thử nghiệm Veo.
- Đăng video, mua credit, đăng ký gói, xoá/che logo hay dấu ✦/"Veo", lách bộ lọc an toàn trẻ em. Dùng bản miễn phí có logo (Dreamina, PixVerse…) cho cảnh thành phẩm.

## d. Làm lại
- T2 C15 khung bản 1 (`mv-khung-hf/T2_C15.webp`) BỎ: bé Na mất mặt/kiểu tóc như Ga, đầu lân thành mặt mèo → máy làm lần 2 (`T2_C15_v2`). Xưởng làm C15 bằng Gemini thì giữ đúng mặt + 2 bím tóc của Na.

## e. Ghi chú cho xưởng
1. Prompt Veo (dán KHOÁ nhân vật của bài trước):
   - T1 C13: `Na stands beside the small red drum, immediately raises one finger, then two, then three, counting to the beat while bouncing happily; she stays inside the frame`
   - T2 C07: `Ga in the yellow tank top sways side to side while beating the small red drum from the first second, laughing`
   - T2 C10: `Na wearing the red paper lion head dances in a small circle around the yard, gold fringe swinging, she stays fully inside the frame`
   - T2 C13: `Na in the lion head jumps up high at second 4 to 6, Ga raises his drumsticks and cheers`
   - T2 C16: `Na and Ga dance side by side laughing out loud from the first second, arms swinging`
2. Đuôi mọi prompt Veo: `the main gesture happens immediately in the first 3 seconds, all characters stay inside the frame`. Veo 3.1 - Lite 720p.
3. Prompt khung Gemini T2 (giữ đúng áo trắng chấm bi + đầu lân đỏ của Na, áo vàng số 8 + còi của Ga, sân gạch, nhà ngói, biển phía sau, 16:9, không chữ): C12 Na đội lân ngồi xổm thấp · C15 Ga đội lân lệch che mắt, Na cầm dùi gõ trống · C19 Na giơ hai tay, Ga giơ cao hai dùi · C13 Na bật nhảy hai chân rời đất, Ga giơ dùi hò reo · C16 hai bé nhảy cạnh nhau cười lớn · C17 hai bé chắp tay cúi chào.
4. Đẩy clip/khung: D:\For Claude Desktop\GaNuNa\clipmv → `git pull`, chép, commit, push nhánh `clip-mv`, không đẩy main. Chỉ đẩy thứ đã QC đạt.
5. QC khung: đúng trang phục · số 8 + còi trên áo Ga (T2) · đúng số người · 5 ngón tay · chắp tay chỉ ở T2 C17 · câu đối không chữ.
6. Mỗi ảnh/clip 1 dòng flow-credit.csv. Kiểm con trỏ nằm trong ô nhập rồi mới gõ.
