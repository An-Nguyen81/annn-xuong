cap_nhat: 2026-12-25 19:55 VN | hieu_luc_den: 2026-12-26 13:41 VN (mục 0 là quyết định của An, giữ tới khi An đổi)
# LỆNH XƯỞNG – Giám đốc MMO viết, Xưởng phim chỉ làm đúng các dòng dưới đây rồi ghi sổ
Luật credit: KENH_NHAC_THIEU_NHI/TET_2027.md mục 4, 4b + mục 0 dưới đây. Flow làm mới 21:33. Xưởng PC chạy lại 25/12 13:52 (Claude in Chrome "Browser 1") – làm tốt: 5 Veo đều 9/10.

## 0. QUYẾT ĐỊNH CỦA AN (Giám đốc giữ mục này khi viết lệnh mới)
- **19/12 17:18 – phim tập 1 trước:** ĐÃ XONG 19/12 22:05 (S17–S21, 21/21 clip, máy đã dựng).
- **19/12 10:23 – "Dồn T1":** ĐÃ XONG 25/12 (T1 C13 Veo 9/10 → T1 đủ 18/18 clip bản D). Quay về 45/45/10.
- **19/12 17:00 – phải bỏ logo phần mềm:** ĐÃ XONG 24/12 (C11, C12, C17 thay bằng Wan). Không tẩy, không che logo.
- **19/12 08:55 – cảnh có clip đạt (Veo ≥ 9, Wan ≥ 8) là xong**, không làm lại (trừ 3 cảnh logo trên). Trước mỗi Veo: xem `clip-mv`, `clip-phim`, `mv-wan`; có clip đạt thì bỏ qua.
- **19/12 17:10 – nhạc T1 làm lại bản V3** (3 phút 20). An chọn xong mới dựng bản cuối; máy đang khoá tự dựng T1 bằng tệp CHO_NHAC.md.
- **Chữ "Veo" và dấu sao ✦ góc phải dưới** có sẵn trên clip Flow: đang chờ An quyết (viec/cho-an-duyet.md). Chưa có lệnh thì làm Veo bình thường, KHÔNG làm lại clip cũ vì 2 dấu này.
- **Thương hiệu là GaNa, không còn "Nu"** (_he-thong/THUONG_HIEU.md).
- Mỗi lúc chỉ 1 phiên bấm Flow.

## a. Hạn mức credit (cộng dồn 18/12 → 26/12 = 450; trừ cột credit flow-credit.csv tới 25/12; OUTRO chia đôi T1/T2)
| Hạng mục | Phân bổ cộng dồn (45/45/10) | Đã dùng | Còn trên sổ | Đêm 25/12 (credit ngày 26/12, 50) |
|---|---|---|---|---|
| T1 | 202,5 | 55 | 147,5 | tối đa 30: C22, C23, C25 (sau T2) |
| T2 | 202,5 | 85 | 117,5 | 20: C12, C17 (C17 chỉ khi khung ≥ 9) |
| GNN001 | 45 | 60 | −15 (An cho dồn phim 19/12) | 0 |

## b. Việc theo thứ tự (hang_muc | canh | loai | nguon | dieu_kien)
1. HE THONG | kết nối | tai | Claude in Chrome | đầu ca kiểm `list_connected_browsers`; rỗng → ghi sổ 1 dòng, dừng ca
2. T1 | C22, C23, C25, C26 khung | tai | Flow (đã QC 9 ngày 25/12) | mở tab Flow mới, tải TỪNG file cách ≥ 10 s → `clip-mv/khung/T1_C22.png`… (0 credit)
3. T2 | C17 khung lần 4 | anh | Nano Banana trong Flow, ref `clip-mv/khung/T2_C16.png` + T2_C04 | prompt mục e.3; QC ≥ 9 → `clip-mv/khung/T2_C17.png`. Vẫn < 9 → vẫn đẩy bản tốt nhất (≥ 8,5) lên `clip-mv/khung/T2_C17.png`, ghi sổ "khung 8,5 – chỉ Wan" → máy mv-hf-wan tự làm clip 0 credit; KHÔNG Veo
4. T2 | C12 | veo | `clip-mv/khung/T2_C12.png` | sau 21:33; QC ≥ 9 → `clip-mv/T2_C12.mp4` (bản Wan 7/10 bị loại)
5. T2 | C17 | veo | khung dòng 3 (≥ 9) | sau dòng 4
6. T1 | C22, C23, C25 | veo | khung dòng 2 | sau dòng 5, còn credit; QC ≥ 9 → `clip-mv/T1_C22.mp4`… (cảnh cho bản V3, dùng được với mọi bản K/L/M/N)
7. T1 | C26 | veo | khung dòng 2 | ngày 27/12 nếu còn
8. MÁY | T1 C24 clip | dung | mv-hf-wan (0 credit) | lần 25/12 bị Cancelled → tự chạy lại; Giám đốc chấm
9. MÁY | T2 C17 khung | anh | hf_khung.py (danh sách chỉ còn T2_C17, quota ZeroGPU mở lại ~26/12 16:30) | Giám đốc chấm; ai đạt trước dùng bản đó

## c. CẤM làm
- MV/bài chưa có DUYET.md. Đổi nhạc chỉ khi An chọn. Bỏ tệp CHO_NHAC.md khi An chưa chọn nhạc V3 (KHÔNG dựng bản cuối T1).
- Veo T1 C21, C24 (C21 bỏ; C24 đi đường Wan), T1 C14, T2 C14, Shorts dọc. Veo lại cảnh đã có clip trên `clip-mv` (T1 18/18 bản D; T2 C01–C11, C13, C15, C16, C19).
- **dung-mv-3d.yml** (nhân vật hình khối). GNN-002, phim hài, cảnh thử nghiệm Veo.
- Đăng video, mua credit, đăng ký gói, xoá/che logo hay dấu ✦/"Veo", lách bộ lọc an toàn trẻ em, đổi cài đặt tải của Chrome. Dùng bản miễn phí có logo (Dreamina, PixVerse…) cho cảnh thành phẩm.

## d. Làm lại
- T2 C12 Wan (`mv-wan/T2_C12_wan.mp4`) LOẠI 7/10: có thêm 1 bé áo xanh hiện ở cửa nhà, đầu lân phình to che hết người Na → làm Veo (dòng 4).
- T2 C17 khung 3 lần chưa đạt (lần 3 `MV_T2/khung/T2_C17c.png` 8,5: mất còi, cúi nhẹ) → lần 4 với prompt mới (e.3).

## e. Ghi chú cho xưởng
1. Prompt Veo (dán KHOÁ nhân vật của bài trước), đuôi: `the main gesture happens immediately in the first 3 seconds, all characters stay inside the frame`. Veo 3.1 - Lite 720p.
   - T2 C12: `Na wearing the red paper lion head crouches low, then slowly rises and shakes the lion head left and right while Ga beats the small red drum behind her; only these two children in the scene`
   - T2 C17: `Na and Ga press their palms together and bow politely toward the camera, then straighten up and smile; Ga's whistle stays on his shoulder`
   - T1 C22: `Grandpa raises one hand and tells a story with gentle gestures while Na on the small stool nods and listens with wide eyes`
   - T1 C23: `Na sings with one hand on her chest, swaying gently, in front of grandma who smiles and claps softly`
   - T1 C25: `Na beside the red drum raises both hands high and bounces to the beat, laughing`
2. Đẩy clip/khung: D:\For Claude Desktop\GaNuNa\clipmv → `git pull`, chép, commit, push nhánh `clip-mv`, không đẩy main. Chỉ đẩy thứ đã QC đạt.
3. Prompt khung T2 C17 lần 4: `Na in the white polka-dot dress and Ga in the yellow tank top stand side by side facing the camera, both lean their upper bodies forward in a clear bow, palms pressed together under the chin. Ga's silver whistle on a red cord hangs to the side over his left shoulder, the big black number 8 on his chest fully visible, not covered by hands. Same yard, tiled house, sea behind, 16:9, no text.`
4. QC khung: đúng trang phục · số 8 + còi trên áo Ga (T2) · đúng số người · 5 ngón tay · chắp tay chỉ ở T2 C17 · câu đối không chữ.
5. Máy An còn ~500 MB RAM: đóng tab không dùng trước ca; chèn prompt bằng `document.execCommand('insertText')`.
6. Mỗi ảnh/clip 1 dòng flow-credit.csv. Kiểm con trỏ nằm trong ô nhập rồi mới gõ.
