cap_nhat: 2026-12-26 19:50 VN | hieu_luc_den: 2026-12-27 13:41 VN (mục 0 là quyết định của An, giữ tới khi An đổi)
# LỆNH XƯỞNG – Giám đốc MMO viết, Xưởng phim chỉ làm đúng các dòng dưới đây rồi ghi sổ
Luật credit: KENH_NHAC_THIEU_NHI/TET_2027.md mục 4, 4b + mục 0 dưới đây. Flow làm mới 21:33. Sáng 26/12 Flow treo vì máy An còn < 800 MB RAM → 0 credit; tới 19:41 xưởng chưa chạy lại. **Nếu có ca trước 21:33: dùng ngay 50 credit 26/12 (Veo trước tải). Sau 21:33: 50 credit 27/12, cùng thứ tự.**

## 0. QUYẾT ĐỊNH CỦA AN (Giám đốc giữ mục này khi viết lệnh mới)
- **19/12 17:18 – phim tập 1 trước:** ĐÃ XONG 19/12 22:05 (S17–S21, 21/21 clip, máy đã dựng).
- **19/12 10:23 – "Dồn T1":** ĐÃ XONG 25/12 (T1 C13 Veo 9/10 → T1 đủ 18/18 clip bản D). Quay về 45/45/10.
- **19/12 17:00 – phải bỏ logo phần mềm:** ĐÃ XONG 24/12 (C11, C12, C17 thay bằng Wan). Không tẩy, không che logo.
- **19/12 08:55 – cảnh có clip đạt (Veo ≥ 9, Wan ≥ 8) là xong**, không làm lại (trừ 3 cảnh logo trên). Trước mỗi Veo: xem `clip-mv`, `clip-phim`, `mv-wan`; có clip đạt thì bỏ qua.
- **19/12 17:10 – nhạc T1 làm lại bản V3** (3 phút 20). An chọn xong mới dựng bản cuối; máy đang khoá tự dựng T1 bằng tệp CHO_NHAC.md.
- **Chữ "Veo" và dấu sao ✦ góc phải dưới** có sẵn trên clip Flow: đang chờ An quyết (viec/cho-an-duyet.md). Chưa có lệnh thì làm Veo bình thường, KHÔNG làm lại clip cũ vì 2 dấu này.
- **Thương hiệu là GaNa, không còn "Nu"** (_he-thong/THUONG_HIEU.md).
- Mỗi lúc chỉ 1 phiên bấm Flow.

## a. Hạn mức credit (cộng dồn 18/12 → 27/12 = 500; trừ cột credit flow-credit.csv tới 26/12 19:41; OUTRO chia đôi T1/T2)
| Hạng mục | Phân bổ cộng dồn (45/45/10) | Đã dùng | Còn trên sổ | Mỗi ngày (50 credit) |
|---|---|---|---|---|
| T1 | 225 | 55 | 170 | tối đa 40: C22, C23, C25, C26 |
| T2 | 225 | 85 | 140 | 10: C12 (C17 chỉ khi khung ≥ 9) |
| GNN001 | 50 | 60 | −10 (An cho dồn phim 19/12) | 0 |

## b. Việc theo thứ tự (hang_muc | canh | loai | nguon | dieu_kien)
1. HE THONG | kết nối + RAM | tai | Claude in Chrome | đầu ca kiểm `list_connected_browsers`; rỗng → ghi sổ 1 dòng, dừng ca. Chỉ mở 1 tab Flow; trang treo > 60 s → đóng tab, ghi sổ 1 dòng, dừng ca (lịch giờ sau thử lại)
2. T2 | C12 | veo | `clip-mv/khung/T2_C12.png` (hoặc ảnh T2-C12 sẵn trong Flow) | QC ≥ 9 → `clip-mv/T2_C12.mp4` (bản Wan 7/10 bị loại)
3. T1 | C22, C23, C25, C26 | veo | ảnh khung ĐANG CÓ trong Flow (QC 9 ngày 25/12) – chọn thẳng làm khung đầu, KHÔNG cần tải về trước | sau dòng 2, mỗi clip QC ≥ 9 → tải clip + khung → `clip-mv/T1_C22.mp4`, `clip-mv/khung/T1_C22.png`… (cảnh cho bản V3)
4. T1 | C22, C23, C25, C26 khung | tai | Flow | nếu dòng 3 chưa tải được: tải TỪNG file cách ≥ 10 s (0 credit)
5. T2 | C17 khung lần 4 | anh | Nano Banana trong Flow, ref `clip-mv/khung/T2_C16.png` + T2_C04 | prompt e.3; QC ≥ 9 → `clip-mv/khung/T2_C17.png` rồi Veo C17 nếu còn credit. < 9 → đẩy bản ≥ 8,5, ghi "khung 8,5 – chỉ Wan"; KHÔNG Veo
6. MÁY | T1 C24 clip | dung | mv-hf-wan (0 credit) | 26/12 16:00 vẫn thiếu quota (63/105 s); từ 26/12 19:50 script tự chờ ≤ 30 phút rồi thử lại → tự chạy; Giám đốc chấm
7. MÁY | T2 C17 khung | anh | hf_khung.py (chỉ T2_C17) | chạy chung mv-hf-wan; Giám đốc chấm; ai đạt trước dùng bản đó

## c. CẤM làm
- MV/bài chưa có DUYET.md. Đổi nhạc chỉ khi An chọn. Bỏ tệp CHO_NHAC.md khi An chưa chọn nhạc V3 (KHÔNG dựng bản cuối T1).
- Veo T1 C21, C24 (C21 bỏ; C24 đi đường Wan), T1 C14, T2 C14, Shorts dọc. Veo lại cảnh đã có clip trên `clip-mv` (T1 18/18 bản D; T2 C01–C11, C13, C15, C16, C19).
- **dung-mv-3d.yml** (nhân vật hình khối). GNN-002, phim hài, cảnh thử nghiệm Veo.
- Đăng video, mua credit, đăng ký gói, xoá/che logo hay dấu ✦/"Veo", lách bộ lọc an toàn trẻ em, đổi cài đặt tải của Chrome. Dùng bản miễn phí có logo (Dreamina, PixVerse…) cho cảnh thành phẩm.

## d. Làm lại
- T2 C12 Wan (`mv-wan/T2_C12_wan.mp4`) LOẠI 7/10: có thêm 1 bé áo xanh hiện ở cửa nhà, đầu lân phình to che hết người Na → làm Veo (dòng 2).
- T2 C17 khung 3 lần chưa đạt (lần 3 `MV_T2/khung/T2_C17c.png` 8,5: mất còi, cúi nhẹ) → lần 4 với prompt mới (e.3).

## e. Ghi chú cho xưởng
1. Prompt Veo (dán KHOÁ nhân vật của bài trước), đuôi: `the main gesture happens immediately in the first 3 seconds, all characters stay inside the frame`. Veo 3.1 - Lite 720p.
   - T2 C12: `Na wearing the red paper lion head crouches low, then slowly rises and shakes the lion head left and right while Ga beats the small red drum behind her; only these two children in the scene`
   - T2 C17: `Na and Ga press their palms together and bow politely toward the camera, then straighten up and smile; Ga's whistle stays on his shoulder`
   - T1 C22: `Grandpa raises one hand and tells a story with gentle gestures while Na on the small stool nods and listens with wide eyes`
   - T1 C23: `Na sings with one hand on her chest, swaying gently, in front of grandma who smiles and claps softly`
   - T1 C25: `Na beside the red drum raises both hands high and bounces to the beat, laughing`
   - T1 C26: `Na and Ga cup their hands around their mouths and call out happily toward the camera, then wave`
2. Đẩy clip/khung: D:\For Claude Desktop\GaNuNa\clipmv → `git pull`, chép, commit, push nhánh `clip-mv`, không đẩy main. Chỉ đẩy thứ đã QC đạt.
3. Prompt khung T2 C17 lần 4: `Na in the white polka-dot dress and Ga in the yellow tank top stand side by side facing the camera, both lean their upper bodies forward in a clear bow, palms pressed together under the chin. Ga's silver whistle on a red cord hangs to the side over his left shoulder, the big black number 8 on his chest fully visible, not covered by hands. Same yard, tiled house, sea behind, 16:9, no text.`
4. QC khung: đúng trang phục · số 8 + còi trên áo Ga (T2) · đúng số người · 5 ngón tay · chắp tay chỉ ở T2 C17 · câu đối không chữ.
5. Máy An còn ~400–800 MB RAM: đóng tab không dùng trước ca, chỉ 1 tab Flow; chèn prompt bằng `document.execCommand('insertText')`.
6. Mỗi ảnh/clip 1 dòng flow-credit.csv. Kiểm con trỏ nằm trong ô nhập rồi mới gõ.
