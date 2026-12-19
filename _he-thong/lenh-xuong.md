cap_nhat: 2026-12-19 11:52 VN | hieu_luc_den: 2026-12-19 21:41 VN (riêng mục 0 là quyết định của An: giữ hiệu lực tới khi T1 đủ clip)
# LỆNH XƯỞNG – Giám đốc MMO viết, Xưởng phim chỉ làm đúng các dòng dưới đây rồi ghi sổ
Luật credit: KENH_NHAC_THIEU_NHI/TET_2027.md mục 4, 4b. Flow còn 0 credit, làm mới 21:33. Lượt ảnh Nano Banana 3: Flow báo mở lại khoảng 10:11 ngày 20/12.

## 0. ƯU TIÊN TUYỆT ĐỐI – An chốt 19/12 10:23: "Dồn T1" (phiên trực tiếp ghi; Giám đốc giữ mục này khi viết lệnh mới)
- **(An 19/12 17:18, ĐỌC TRƯỚC, thay các dòng dưới nếu trái) "Xong nhạc là phải ra full tập Film đầu liền vì Fanpage Film được bật kiếm tiền sẵn rồi"** → nhạc T1 đang làm lại bản V3, MV chưa dựng cuối được, nên **50 credit tối 19/12 (21:33) làm 5 cảnh phim GNN-001: S17 → S18 → S19 → S20 → S21** (khung `clip-phim` gnn001/khung/, động tác theo GNN_S17–S21 trong canh_mv.json, QC ≥ 9/10, đẩy `clip-phim` gnn001/S17.mp4…). Đủ 21 clip → dựng bằng _tools/dung_gnn001v5.py, gửi An. An nói khác lúc 21:30 thì theo An. Từ 21:33 ngày 20/12: dồn T1 trở lại.
- **Thương hiệu là GaNa, không còn "Nu"** (_he-thong/THUONG_HIEU.md).
- **100% credit Flow từ lượt làm mới 21:33 ngày 20/12 dành cho T1 tới khi T1 đủ clip.** T2, GNN-001: 0 credit trong thời gian đó. T1 đủ clip → quay về 45/45/10. Mục này thay bảng a và mọi dòng trái với nó.
- **T1 còn thiếu 4 clip: C07, C13, C16, C20** (cập nhật 2026-12-19 12:15; C11 vừa xong bằng PixVerse, 9/10, đã ở `clip-mv`). Khung đủ ở `clip-mv/khung/`.
- **Wan (0 credit), chạy từ 19:50 khi HF mở lại quota:** C07, C16 (máy tự chạy 19:53, không cần bấm). Clip ≥ 8/10 thì chép vào `clip-mv` (luật An 19/12 08:55).
- **Veo sau 21:33 tối 19/12 (tối đa 5 clip = 50 credit):** C13 → C20, rồi C16, C07 nếu Wan không đạt.
  - C16 lấy khung M2: ông bà bắt đầu vỗ tay ngay giây đầu. C20 lấy khung C19: hai bé nắm tay đi vòng tròn, cánh đào rơi.
- Trước mỗi lượt Veo: xem `clip-mv` và `mv-wan`, có clip đạt rồi thì bỏ qua.
- Đủ clip → dung-mv-flow.yml cho T1 bản trọn bài, QC, gửi An. Không đăng kênh khi An chưa duyệt. BẢNG DỰNG D15 đã sửa C10 từ giây 0. Máy TỰ dựng bản trọn bài khi `clip-mv` đủ clip (dòng 5 mục b).
- Mỗi lúc chỉ 1 phiên bấm Flow.
- **An chốt 19/12 17:00 (THAY "giữ logo" lúc 11:16): phải bỏ logo phần mềm** → C06, C08, C09, C11, C12, C17 LÀM LẠI 1 lần bằng Wan hoặc Veo, chép đè đúng tên lên `clip-mv`. Không tẩy, không che logo. Danh sách máy đọc: `clip_logo` trong canh_mv.json. Wan làm C06, C08, C09, C12, C17 trước; Veo làm C13, C20, C16, C07, C11.
- **Nhạc T1 đang làm lại** (TT-20261217/v3, 3 phút 20, rõ lời). An nghe chọn rồi mới dựng bản cuối.
- **Tối 19/12: phiên trực tiếp với An tự bấm 5 Veo (phim S17–S21) lúc 21:34.** Xưởng PC (21:43) và máy ảo: KHÔNG bấm Veo trước 22:15; sau 22:15 nếu Flow vẫn còn credit và `clip-mv` chưa có các cảnh đó thì làm tiếp phần còn thiếu theo mục này.

## a. Hạn mức credit (phân bổ cộng dồn 18–19/12 theo 45/45/10, trừ cột credit flow-credit.csv)
| Hạng mục | Cộng dồn (100) | Đã dùng | Còn |
|---|---|---|---|
| T1 | 45 | 45 (40 + nửa OUTRO) | 0 |
| T2 | 45 | 45 (40 + nửa OUTRO) | 0 |
| GNN001 | 10 | 10 | 0 |
Từ 21:33 tối 19/12: +50, toàn bộ cho T1 (mục 0). T1 đủ clip mà còn credit → T2 C07, rồi T2 C10.

## b. Việc theo thứ tự (hang_muc | canh | loai | nguon | dieu_kien)
1. T1 | C07, C11, C16 | máy tự làm Wan | mv-hf-wan.yml 19:53 | 0 credit; xem `mv-wan`, đạt ≥ 8/10 → chép vào thư mục gốc `clip-mv` đúng tên `T1_C07.mp4`
2. T1 | C13 | veo | khung T1_C13 | sau 21:33; BẮT BUỘC Veo (đoạn dựng 7,7 s, Wan không phủ được)
3. T1 | C20 | veo | khung T1_C20 | sau 21:33; đoạn dựng 6,0 s
4. T1 | C16, C07, C11 | veo | khung cùng tên | chỉ cảnh nào chưa có clip đạt ở dòng 1
5. T1 | bản trọn bài | dựng | máy TỰ dựng trong ≤ 1 giờ sau khi `clip-mv` đủ 20 cảnh, QC máy đạt thì tự gửi Telegram | không bấm tay, trừ khi quá 2 giờ chưa thấy
6. T2 | C07, C10 | veo | khung cùng tên | chỉ khi T1 đủ clip và còn credit
7. T2 | C05, C06, C08, C09, C11 | máy tự làm Wan | khung đã có | tự chạy sau khi T1 hết việc Wan
8. T2 | C12, C13, C15, C16, C17, C19 khung | anh | MV_FLOW_LICH T2, tham chiếu M1 | khi có lượt ảnh (khoảng 10:11 ngày 20/12), QC ≥ 9/10, đẩy `clip-mv/khung/`

## c. CẤM làm
- MV/bài chưa có DUYET.md; nhạc V2 và T3. Đổi nhạc chỉ khi An sửa DUYET.md.
- Làm lại cảnh đã có clip đạt trên `clip-mv` (luật An 08:55). Veo cho T1 C14, T2 C14, Shorts dọc.
- **dung-mv-3d.yml** (nhân vật hình khối). GNN-002, phim hài, cảnh thử nghiệm Veo.
- Đăng video, mua credit, đăng ký gói Dreamina/Canva, xoá logo, lách bộ lọc an toàn trẻ em của Cloudinary.
- Không có hạng mục nào An nhắn "dừng" (sổ xưởng 10:20).

## d. Làm lại
Không có.

## e. Ghi chú cho xưởng
1. **Prompt Veo tối nay** (dán KHOÁ của T1 trước, thêm đuôi ở e4):
   - C13: `Na stands beside the small red drum, immediately raises one finger, then two, then three, counting to the beat while bouncing happily; she stays inside the frame`
   - C20: `Na and Ga hold hands and dance slowly around in a small circle, both stay fully visible, pink peach petals falling gently`
   - C16: `Grandpa and Grandma sit on bamboo chairs and start clapping their hands from the very first second, smiling warmly, gentle nods`
   - C07: `Ga keeps forearms crossed flat over his chest and bows politely to Grandma from the first second, NOT praying hands; Grandma laughs warmly`
   - C11: `Ga gives a big thumbs up to the camera in the first second and keeps it up, grinning, small happy bounces`
2. **Độ dài clip cần có:** C07 6,1 s · C11 6,2 s · C16 6,1 s · C20 6,0 s (Wan 5 s phủ được nhờ làm chậm) · C13 7,7 s. Clip Wan bị rút còn 3,5 s như C15 thì KHÔNG dùng được cho các cảnh này.
3. Đẩy clip/khung: thư mục D:\For Claude Desktop\GaNuNa\clipmv → `git pull`, chép, commit, push nhánh `clip-mv`, không đẩy vào main. Chỉ chép clip ĐÃ QC đạt vào thư mục gốc: đủ 20 tệp (18 clip + ảnh C14 + OUTRO) là máy dựng ngay.
4. Đuôi prompt Veo: `the main gesture happens immediately in the first 3 seconds, all characters stay inside the frame`. Dùng Veo 3.1 - Lite 720p.
5. QC khung: đúng áo dài + khăn (T1) · số 8 + còi trên áo Ga (T2) · trống đeo cổ · đúng số người · 5 ngón tay · câu đối không chữ (đã thêm vào KHOÁ T2).
6. Mỗi ảnh/clip 1 dòng flow-credit.csv. Mỗi lúc 1 phiên bấm Flow; kiểm con trỏ nằm trong ô nhập rồi mới gõ.
