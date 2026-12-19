# Tiến độ MV Tết 2027 (cập nhật bởi Xưởng phim mỗi lượt; Giám đốc MMO báo An hằng ngày)
Phân bổ credit Flow An duyệt 17/12 (sửa 17:05): T1 45% · T2 45% · GNN-001 10% (18/12–05/01). Khung đã được An duyệt trước – xưởng tự QC ≥ 9/10 rồi làm Veo. Hạn QC xong: 10/01/2027.
Cổng: chưa có DUYET.md trong thư mục bài → không làm khung/Veo cho MV đó.

| MV | Nhạc An duyệt | Khung duyệt | Clip Veo xong | Đạt QC | Dựng | QC MV | Gửi An |
|---|---|---|---|---|---|---|---|
| T1 Chúc Tết Ông Bà (18 Veo, Shorts cắt từ MV) | ✅ bản D (17/12) | M1, M2 + C01–C11, C14 (ảnh), C19; C12, C13, C15 phiên khác vừa vẽ, chờ phiên đó ghi sổ | C01, C02, C03, C04 (Wan), C05 (Wan), C10, C19 (Canva) (7/18) | 7/18 | xem trước D01–D06 34,9 s, QC đạt, đã gửi 19/12 09:06; cần C06 để nối tiếp | – | – |
| T2 Múa Lân (17 Veo, Shorts cắt từ MV) | ✅ bản A (17/12, lời chưa rõ → karaoke bắt buộc) | M1 + C01–C11, C14 (ảnh) | C01, C02, C03, C04 (4/17) | 4/17 | xem trước D01–D03 20,7 s trên Actions, QC đạt, chưa gửi (chưa đủ 4 đoạn; cần C05) | – | – |
| Outro chung | – | 1/1 | 1/1 | 1/1 | – | – | – |
| GNN-001 v5 (S17–S21 còn lại) | – | 21/21 | 16/21 | 16/21 | – | – | – |

## Lỗi & cách xử lý
- 17/12: An duyệt nhạc T1 + T2, đã có DUYET.md 2 bài. Flow hết credit hôm nay → khung đầu bắt đầu từ lượt sau 21:33 VN (ưu tiên: 1 khung mẫu trang phục Tết + khung Cảnh 1–2 mỗi MV).
- 17/12 17:05: An "tao duyệt hết làm đi" → tỷ lệ 45/45/10, bỏ chờ duyệt khung (xưởng tự QC, vẫn gửi lưới Telegram để An xem).
- 17/12 17:24: chạy dự phòng – thiếu lệnh (chưa có _he-thong/lenh-xuong.md). Chrome + Flow kết nối OK, Flow báo 0 credit (làm mới 21:33) → không làm khung/Veo, không dùng credit. Telegram: không có tin "dừng"/chê khung. Lượt sau 21:33: khung mẫu trang phục Tết → Cảnh 1–2 T1/T2.
- 17/12 18:24: chạy dự phòng – thiếu lệnh (vẫn chưa có _he-thong/lenh-xuong.md). Máy An kết nối OK; Telegram không có tin "dừng"/chê khung. Chưa tới giờ làm mới credit Flow (21:33) → không làm khung/Veo, 0 credit dùng. Lượt sau 21:33: khung mẫu trang phục Tết → Cảnh 1–2 T1/T2 (45/45/10).
- 17/12 19:23: chạy dự phòng – thiếu lệnh (vẫn chưa có _he-thong/lenh-xuong.md). Chrome + Flow kết nối OK, Flow báo "đã dùng hết tín dụng" (làm mới 21:33) → không làm khung/Veo, 0 credit dùng. Telegram: getUpdates lỗi 409 (bot đang có webhook – có thể n8n) → không đọc được tin "dừng"; KHÔNG tự xoá webhook. Giám đốc cần quyết cách xưởng đọc lệnh Telegram (đọc từ n8n/file log thay getUpdates). Lượt sau 21:33: khung mẫu trang phục Tết → Cảnh 1–2 T1/T2 (45/45/10).
- 17/12 20:05 (Giám đốc MMO): đã viết _he-thong/lenh-xuong.md + MV_FLOW_LICH.md cho T1, T2 (16 Veo/MV, cảnh 14 làm FFmpeg, Shorts từ clip 16:9 nền mờ → 0 Veo dọc). Bảng GNN-001 sửa 10/21 → 15/21 theo TAP/GNN-001_V5_LAM_LAI.md (S11–S15 đã xong). Telegram 409: xưởng đọc tin An qua Telegram Web trong Chrome (chỉ đọc), không xoá webhook.
- 17/12 20:23 (xưởng): có lệnh (hiệu lực đến 18/12 21:30). Trước 21:33 định làm việc 0 credit (khung M1/M2, tải GNN001 S01–S05) nhưng KHÔNG chạy được: Claude in Chrome báo 2 trình duyệt cùng kết nối ("Browser 1" 9d1dba87…, "Browser 2" 03583c4a…, đều Windows), chưa chọn cái nào; tool cấm xưởng tự chọn, phiên tự chạy không hỏi được An → 0 khung, 0 credit dùng. Cách xử lý: An tắt/gỡ extension Claude ở trình duyệt không dùng (Brave?) hoặc đặt tên rõ "Chrome An" để chỉ còn 1 trình duyệt kết nối. Telegram chưa đọc được lượt này (cần Chrome).
- 17/12 21:23 (xưởng): vẫn kẹt Chrome – Claude in Chrome báo 2 trình duyệt kết nối ("Browser 1" 9d1dba87…, "Browser 2" 03583c4a…), chưa chọn; xưởng không được tự chọn, phiên tự chạy không hỏi An được → 0 khung, 0 Veo, 0 credit; không tải được GNN001 S01–S05, không đọc được Telegram Web (coi như không có lệnh dừng). Lượt sau (22:23) gặp lại lỗi này thì credit ngày 18/12 (làm mới 21:33) chưa dùng, vẫn còn hạn đến 21:33 tối 18/12. Cần An: gỡ/tắt extension Claude ở trình duyệt không dùng (Brave?) để chỉ còn 1 Chrome kết nối, hoặc chọn sẵn trình duyệt trong 1 phiên có người.
- 17/12 22:48 (xưởng, lượt tự chạy): Chrome "Browser 1" (03583c4a…) đã là trình duyệt duy nhất, kết nối OK. Mở Flow thấy MỘT PHIÊN KHÁC đang làm trên cùng dự án (Flow agent "Na and Ga Character Concepts"): đã có khung T1-M1, T1-M2, T2-M1 (sửa câu đối trơn), T1-C01–C04 + T1-C04b, T2-C01–C04; Veo 3.1 Lite 720p xong T1-C01, T2-C01, T1-C02, T2-C02 (kiểm lại 22:58; đúng thứ tự mục b.7–10 của lệnh). Để tránh làm trùng/đốt credit hai lần, lượt này KHÔNG tạo ảnh/Veo, KHÔNG ghi dòng flow-credit.csv (phiên đang làm phải tự ghi). Cần Giám đốc/An: đối chiếu flow-credit.csv với thư viện Flow ngày 17–18/12; nếu phiên kia không ghi sổ thì lượt xưởng kế tiếp bổ sung dòng theo thư viện Flow (đã thấy 4 Veo = 40 credit + khung Nano Banana).
- 17/12 22:23 (xưởng, ngày credit 18/12): Chrome chỉ còn 1 trình duyệt kết nối (Google Chrome 159, không phải Brave) → chạy được. Flow đổi giao diện: tạo ảnh qua khung "tác nhân" bên phải (Nano Banana 3, 0 credit/ảnh); Veo qua nút "Tạo ảnh động" trên ảnh → phải đổi Omni 1.2 Flash 360p → **Veo 3.1 - Lite 720p 8s (10 credit)** mỗi lần. Đã làm: khung T1 M1, M2, C01–C04 (C04 lần 1 lọt 4 nhân vật → làm lại C04b chỉ Na+Ga); T2 M1 (sửa câu đối có chữ → giấy đỏ trơn), C01–C04. Lưới 11 khung đã gửi Telegram (ảnh + tin "khung T1/T2 ngày 18/12 – đã tự QC…"). Telegram Web: không có tin "dừng"/chê khung của An. Veo: T1 C01, T2 C01, T1 C02, T2 C02 (đạt QC 9–9.5/10), T1 C03 (vay ngày sau, 10 credit) → Flow hết 50/50 credit.
- Lỗi tải: (1) Chrome chặn tải nhiều file liên tiếp trên cùng tab (file .tmp không xuất hiện) → cách xử lý: mỗi lần tải chờ ≥ 5 s rồi chuyển file bằng PowerShell trước lần tải sau; kẹt thì mở tab Flow mới (tab mới tải được ngay). (2) ~23:00 Chrome/extension mất kết nối và máy An rời bridge (có thể ngủ) → **T2_C02.mp4 chưa tải về máy**, **T1 C03 chưa QC/chưa tải** (clip nằm sẵn trong Flow, không tốn thêm credit). Lượt sau: QC T1 C03 (sai → ghi LÀM LẠI, làm lại lần 2 bằng credit T1), tải T2_C02 + T1_C03 vào MV_T*/clip.
- Không có lay_clip.ps1 trên máy An → tải clip bằng nút Tải xuống 720p của Flow (ra Downloads dạng .tmp) rồi đổi tên bằng PowerShell; kiểm đầu file "ftyp" = mp4 hợp lệ.
- Việc 12 (GNN001 tải S01–S05) chưa làm lượt này do máy mất kết nối; GNN001 còn 5 credit cộng dồn, chưa làm clip.
- Credit ngày 18/12: T1 dùng 30 (C01, C02, C03 – trong đó 7,5 là vay ngày sau), T2 dùng 20, GNN001 0, OUTRO 0. Giám đốc trừ phần vay ở lệnh sau.
- **18/12 09:10 (xưởng) – DỪNG phần trình duyệt: "Browser 1" (03583c4a…) thực ra là BRAVE, không phải Google Chrome.** Bằng chứng trên máy An: không có tiến trình chrome.exe nào, chỉ có brave.exe (bật 08:51:39); chrome-native-host.exe của extension Claude do brave.exe gọi lên lúc 08:51:52, khớp giờ "Browser 1" kết nối; tab Flow xưởng mở hiện trong cửa sổ Brave. Lưu ý: Brave tự khai là "Google Chrome 159" và navigator.brave = false → KHÔNG dùng thông tin này để phân biệt (cách kiểm trước đây có thể đã nhầm); phải xem tiến trình cha của chrome-native-host.exe. Xưởng đã lỡ mở 1 tab Flow trong Brave (chỉ tải trang, không bấm gì, không tốn credit), đã đóng tab khi phát hiện. Theo luật "không dùng Brave" → không mở lại.
  - Chưa làm được vì vậy: QC + tải T1 C03, tải T2 C02, tải GNN001 S02–S05, đọc Telegram Web (không rõ An có nhắn "dừng" hay không). 0 ảnh, 0 Veo, 0 credit → không thêm dòng flow-credit.csv.
  - Cần An chọn 1: (a) mở Google Chrome (extension Claude đã cài sẵn ở hồ sơ Default) và cho deviceId của Chrome, nhiều khả năng là 9d1dba87… (chưa kiểm được); hoặc (b) cho phép xưởng làm Flow trong Brave. Cần trước 21:33 tối 18/12 để không lỡ 50 credit ngày 19/12. Giám đốc: cập nhật deviceId trong lời nhắc của xưởng sau khi An chọn.
- 18/12 09:10 (xưởng, 0 credit, không cần trình duyệt): GNN001 S01 đã có sẵn trên máy dưới tên Drone_flying_over_house_roofs_587a2857.mp4 (1280x720, 8 s) → copy thành GNN001_V5/S01.mp4, MD5 khớp. Còn thiếu S02–S05. Lưu ý dựng: khoảng giữa clip S01 có chuyển cảnh mờ từ toàn cảnh biển sang vườn/ruộng, chưa thấy kết ở sân nhà như storyboard → khi dựng cân nhắc chỉ dùng phần đầu (~2 s).
- 18/12 09:10: 2 file lạc trong GNN001_V5, chưa xoá: Boy_and_girl_walking_toward_35930433.mp4 (trùng hệt S11) và Boy_beating_drum_girl_giggling_80c3937a.mp4 (Na/Ga mặc đồ phim, Na đội đầu lân, nền có đèn lồng + quất; không khớp cảnh nào của GNN-001, không có trong flow-credit.csv) → Giám đốc xem có dùng cho T2 không.
- Máy An lúc 09:03: RAM trống ~600 MB/8 GB, CPU 100% → trang Flow tải rất chậm, chụp màn hình lỗi liên tục.
- 18/12 09:24 (xưởng): vẫn kẹt như 09:10 – chỉ có "Browser 1" (03583c4a…) kết nối, máy An không có chrome.exe, chỉ có brave.exe (bật 08:51) → là Brave, KHÔNG mở. 0 ảnh, 0 Veo, 0 credit. Việc còn lại trong lệnh đều cần Flow (QC + tải T1 C03, tải T2 C02, tải GNN001 S02–S05); chưa hạng mục nào đủ clip để dựng. Chưa đọc được Telegram Web. Đã báo An lúc 09:25 (lượt sau trong ngày 18/12 không báo lại nếu vẫn lỗi này). Không tự nối lượt; chờ lịch mỗi giờ.
- **18/12 10:24–10:35 (xưởng, Brave – An đã cho phép 09:20): hết kẹt trình duyệt, làm xong toàn bộ việc còn lại của lệnh. 0 credit** (Flow báo hết credit, làm mới 21:33).
  - T1 C03: tải 720p, QC 9/10 (đúng ông nội, áo dài nâu, hiên nhà; ông cười, đưa tay mời thay vì chỉ gật đầu).
  - T2 C02: file lạ `GNN001_V5/Boy_beating_drum_girl_giggling_80c3937a.mp4` chính là T2 C02 (khớp khung C02) → copy vào MV_T2/clip/T2_C02.mp4. File gốc để nguyên.
  - GNN001 S02–S05: đã tải đủ (1280x720, 8 s), xem khung giữa clip thấy đúng cảnh và nhân vật → máy có đủ S01–S15. Còn S16–S21 (6 Veo).
  - Bản xem trước ghép lại theo mốc giờ lịch + nhạc DUYET.md: XEM_TRUOC/T1_xem_truoc.mp4 (20 s), T2_xem_truoc.mp4 (12 s). CHƯA gửi Telegram vì hôm nay đã gửi bản cũ lúc 09:18 (tối đa 1 lần/ngày) → gửi bản mới nhất từ 19/12.
  - Telegram Web đọc được: An không nhắn "dừng" hay chê khung sau lưới khung 17/12 22:44.
  - Cách tải ổn định: lọc "Video" trong Flow, bấm nút tải, chờ 10 s rồi mới bấm clip kế tiếp → 5/5 file về đủ, không phải tải lại trang.
- **Cần Giám đốc viết vào lệnh mới trước 21:30** (lệnh hiện tại hết hiệu lực lúc đó và chỉ có khung đến C04): khung T1 C05–C09, T2 C05–C09 (0 credit) và Veo ngày credit 19/12; đã có sẵn khung đạt QC cho T1 C04b, T2 C03, T2 C04. Nhớ trừ phần T1 vay (7,5 credit).
- **Cần Giám đốc/An xác nhận:** workflow "MV Tet - khung Flow thanh video tren Kaggle (Wan 2.2)" đang chạy cho T1 C03–C04, T2 C03–C04 là cảnh CÓ nhân vật, trong khi DUYET.md và lệnh mục c cấm Wan cho cảnh có nhân vật. Ghi chú trong workflow dẫn lời An 18/12 10:11, xưởng không kiểm chứng được → xưởng chưa dùng clip Wan vào bản dựng.
- 18/12 11:25 (xưởng): lệnh hiện tại đã làm hết (mục 1–12), 0 ảnh, 0 Veo, 0 credit. Không mở Flow (sổ ghi còn 0 credit, làm mới 21:33). Telegram Web: tin cuối trong chat An-AI-Agent vẫn là bản xem trước 09:18, An chưa nhắn gì mới. Workflow Kaggle Wan (chạy từ 10:12) vẫn đang chạy, chưa có clip. Chờ lệnh mới của Giám đốc (khung C05–C09 + Veo ngày credit 19/12); không tự nối lượt.
- **18/12 11:57 (Giám đốc MMO):**
  - **Khung T2 C03 KHÔNG đạt (xem lại ảnh gốc):** áo Ga mất số 8 và mất còi; storyboard C03 chỉ có Na. Đã chặn trước khi làm Veo (tránh mất 10 credit) → làm lại C03b. Clip Wan thử T2_C03 dùng khung này nên cũng loại.
  - **Khung T2 C04 lệch đạo cụ:** trống chân gỗ, trong khi M1/C02/C03 là trống đeo cổ → làm lại C04b (0 credit).
  - **Mốc cảnh cũ sai so với lời hát thật:** đã căn lời từng chữ (canh_vi.json; phủ tiếng hát T1 89%, T2 95%). T1 hát từ giây 8,2 và có 10 s nhạc không lời ở 80,9–90,9; mốc kế hoạch để "khoanh tay cúi đầu" ở 0:06 nhưng thật ra hát ở 18,5 s → thay bằng BẢNG DỰNG trong MV_FLOW_LICH.md. Bản xem trước ghép theo mốc cũ bị lệch lời, không gửi An nữa.
  - Số clip cần: T1 18 (thêm C19, C20), T2 17 (thêm C19), OUTRO 1 → còn 31 clip.
  - Dựng chuyển sang GitHub Actions (dung-mv-flow.yml): karaoke, Shorts, −14 LUFS, tự QC; máy An không phải dựng.
- **18/12 12:24–12:40 (xưởng, Brave; 0 credit): xong dòng 1–6 của lệnh 11:57, dòng 7 làm được 2/4 cảnh, dòng 8 mới gửi lưới.**
  - Dòng 1: 5 clip T1 C01–C03, T2 C01–C02 đã lên nhánh `clip-mv`, MD5 trên GitHub khớp máy An (cả 5). Bản clone để dùng lại: D:\For Claude Desktop\GaNuNa\clipmv.
  - Dòng 2: dung-mv-flow.yml xem_truoc chạy xong cho T1 và T2, QC tự động đạt, kết quả ở release `mv-dung`. T1 chỉ có 1 đoạn liền (D01), T2 có 2 (D01–D02) → chưa đủ 4 đoạn nên gui_tg=0.
  - Dòng 3–6: khung T2 C03b, T1 C19, T2 C05, T2 C06, OUTRO đạt 9–9,5/10.
  - Dòng 7: T1 C05 đạt. **T1 C06 KHÔNG đạt**: Na chắp tay trước ngực, không khoanh tay (đầu cúi và ông xoa đầu đúng). C07, C08 chưa làm.
  - Dòng 8: T2 C04b chưa làm. Lưới 6 khung đạt đã gửi Telegram (tin 2765).
  - **Hết lượt ảnh Nano Banana 3**: lúc 12:27 Flow báo còn 2 ảnh, làm mới sau khoảng 10 giờ (~22:30). Flow mời chuyển sang Nano Banana 2 Lite / 2.1; xưởng không chuyển vì lệnh mục e6 ghi hết lượt thì dừng.
  - Còn nợ khi có lượt ảnh: T1 C06 (lần 2), C07, C08, T2 C04b. Gợi ý prompt C06/C07: `forearms crossed flat over the chest, each hand resting on the opposite upper arm, NOT praying hands, NOT clasped hands`.
  - **Giám đốc xem:** bóng đổ của nhân vật ngả sang TRÁI (nắng thực tế từ bên phải) ở các khung mới, giống M1 đã duyệt của cả T1 và T2. Xưởng chấm đạt vì liền mạch với M1 và các clip đã có; nếu bắt buộc nắng từ trái thì phải làm lại từ M1.
  - Veo sau 21:33 đã đủ khung: T2 C03 (C03b), T1 C19, T2 C05, OUTRO; GNN001 S16 có sẵn. Telegram Web: An chưa nhắn gì mới (tin cuối 09:18). Không tự nối lượt.
- 18/12 13:24 (xưởng): không còn việc làm được ngay. Dòng 1–6 của lệnh 11:57 đã xong; còn nợ 4 khung (T1 C06 lần 2, C07, C08, T2 C04b) phải chờ lượt ảnh Nano Banana (~22:30, theo số đọc lúc 12:27), Veo chờ credit 21:33. Không mở Flow. Telegram Web: tin cuối vẫn là lưới khung 12:35, An chưa nhắn gì mới. 0 ảnh, 0 Veo, 0 credit. Không tự nối lượt; chờ lịch mỗi giờ.
- **18/12 19:55 (Giám đốc MMO):**
  - Kaggle Wan lượt 50215388796 đỏ vì kernel xếp hàng GPU T4 suốt 5 giờ 30, chưa hề chạy (19:45 vẫn xếp hàng, > 9 giờ). Không phải lỗi mã. Đã đổi workflow: không ngồi chờ, cứ 3 giờ ghé lấy kết quả ~1 phút; sau 24 giờ vẫn kẹt thì tự đẩy lại. Nguyên nhân xếp hàng chưa xác định.
  - Thêm đường 0 credit thứ hai: mv-hf-wan.yml (HF ZeroGPU, Wan 2.2 bản nhanh). Chạy thật 3 clip, 55–57 s/clip, 832x480, 5 s. Xem bằng khung trích (chưa xem chuyển động liên tục): T1_C03_wan 8,5/10 (ông gật đầu đúng storyboard; cánh hoa rơi hơi giống bướm) · T1_C04_wan loại (Na chạy ra khỏi khung) · T1_C04_wan2 8,5/10 (Ga hỏi, Na chỉ tay rồi nhún nhảy; nhoè nhẹ khi nhảy). Kém Veo ở độ nét (480p so với 720p) và thời lượng (5 s so với 8 s).
  - Xem lại 5 clip Veo trên clip-mv + 2 bản xem trước: đúng nhân vật, trang phục liền mạch, karaoke đúng chỗ. Chấp nhận hướng nắng theo M1.
  - Xưởng PC không có nhịp tim từ 13:24 tới 19:55 (chưa rõ lý do).
- **19/12 08:40 (phiên trực tiếp với An, lượt máy ảo):**
  - Xưởng phim PC bị hệ thống tắt 21:44 tối 18/12 (device_absent). An duyệt bật lại, đã bật 08:36. Lượt chạy 08:36 KHÔNG có quyền dùng PC (no_signed_approval) → chỉ chạy cloud, cần An bấm chạy/duyệt trong ứng dụng Claude trên PC.
  - Máy ảo: chưa tồn tại, An đang ở bước đăng ký Oracle.
  - An yêu cầu: "xong MV nhạc còn ra Film hài Ga Na cho Fanpage" → Giám đốc xếp sau 2 MV Tết: GNN-001 (còn S16–S21). Tỷ lệ credit 45/45/10 giữ nguyên. Đăng Fanpage chờ An duyệt.
  - Làm trước 0 credit: TAP/gnn001v5_thoai.json (27 câu theo cột Thoại) + chạy tts-ganuna.yml → TAP/audio_gnn001v5_thoai/. Mốc "at" là tạm, căn lại theo clip khi dựng.
- **19/12 08:37 (xưởng): lượt chạy trên cloud, KHÔNG nối được máy An và không có trình duyệt → 0 ảnh, 0 Veo, 0 credit, chưa làm được dòng nào của lệnh 18/12 19:55.**
  - Dòng 1 (đẩy khung lên `clip-mv/khung/`) vẫn chưa làm: nhánh `clip-mv` chỉ có 5 clip cũ. Khung T1 C05, C19, T2 C03b, C05, C06, OUTRO chỉ nằm trên ổ D máy An; release `mv-khung` không có. Dòng 2–12 cần Flow hoặc clip mới từ Flow.
  - Nguyên nhân: như mục 08:40 phía trên (no_signed_approval). Lượt này xác nhận đúng: không có công cụ máy An, không có trình duyệt; tác vụ chưa gắn mã máy. Các lượt theo lịch sau có thể gặp lại lỗi này tới khi An duyệt trong ứng dụng Claude trên PC.
  - Không ghi nhịp "pc|" vì lượt này không chạy trên PC; nhịp PC cuối vẫn là 18/12 13:24.
  - Theo sổ, 50 credit của ngày 19/12 chưa dùng và sẽ làm mới lúc 21:33 tối nay (chưa mở Flow để kiểm số dư).
  - Telegram Web không đọc được lượt này → chưa biết An có nhắn "dừng" hay không.
  - Đã báo An về lỗi máy không gắn (19/12); lượt sau cùng lỗi thì KHÔNG báo lại. Không tự nối lượt.
- **19/12 08:47 (phiên trực tiếp với An):** An đã đẩy 6 khung đạt lên `clip-mv/khung/` (T1 C05, C19; T2 C03 từ C03b, C05, C06; OUTRO; .png) → dòng 1 của lệnh 18/12 19:55 XONG. mv-hf-wan chạy: ra T1_C05_wan (61 s), sau đó hết hạn mức HF ZeroGPU trong ngày (mở lại ~19:47; cron 21:41 tự làm tiếp T1 C19, T2 C03). Kaggle vẫn xếp hàng, quá 24 giờ sẽ tự đẩy lại với khung mới. Clip Wan chưa đưa vào bản dựng (chờ An trả lời). Dòng 2–12 vẫn chờ lượt xưởng chạy được trên PC. An xác nhận dùng Brave đang mở sẵn, tab Flow của xưởng còn đó.
- **19/12 08:55 – LUẬT MỚI AN RA (Giám đốc đưa vào lệnh 11:41; xưởng áp dụng ngay):** "Sử dụng tất cả các công cụ, cảnh nào xong thì done làm cảnh khác không tiêu tốn để làm 1 cảnh mà nhiều lần."
  - Cảnh có 1 clip đạt (Veo ≥ 9, Wan ≥ 8) trên nhánh `clip-mv` = XONG, không tool nào làm lại. Trước mỗi Veo phải xem `clip-mv`: có file cảnh đó rồi thì bỏ qua, sang cảnh kế. Clip hỏng nặng mới làm lại, tối đa 1 lần, và xếp xuống cuối hàng.
  - Wan (clip 5 s) chỉ làm đoạn ngắn; đoạn dài để Veo: danh sách `chi_veo` trong _tools/kaggle/canh_mv.json. Vì vậy T2 C05, C06 chuyển sang Wan → 10 credit Veo của T2 C05 (dòng 5 lệnh cũ) nên dùng cho cảnh `chi_veo` kế tiếp của T2 khi có khung.
  - HF lấy 3 cảnh đầu hàng, Kaggle lấy phần sau, không làm trùng nhau. Bỏ so sánh Wan với Veo.
  - T1 C04 (Wan 8,5), T1 C05 (Wan 8,5) đã chép vào `clip-mv` = XONG.
- **19/12 08:57 (phiên trực tiếp) – An: "Dùng thêm con khác tương tự Veo mà làm, miễn sao đồng nhất nhân vật & yêu cầu là được".** Được dùng công cụ ngoài Flow/Wan, điều kiện: giữ đúng nhân vật, đạt QC, không mua credit.
  - Cloudinary image-to-video (gói Free, 8 s 720p): T1 C19 BỊ CHẶN bởi bộ lọc an toàn trẻ em của họ, 0 clip. Không thử lại với cảnh có Na/Ga, không sửa prompt để lách. Chỉ xét cho cảnh không có nhân vật.
  - Canva (engine h3max, 768p, 9 s, không tiếng): T1 C19 đã ra clip, https://www.canva.com/V/VAHeIbsPlAo. CHƯA QC: mạng phiên cloud không tải được từ Canva; chờ An xem. Dùng khung làm ảnh tham chiếu, không chắc là khung đầu. Chưa làm thêm cảnh nào bằng Canva cho tới khi cảnh này đạt. Xưởng: tạm CHƯA làm Veo T1 C19, làm T2 C03 và OUTRO trước.
- **19/12 09:20 (phiên trực tiếp với An):**
  - T1 C19 (Canva h3max, 9,4 s, 1344x768): QC 9,5/10, An đã đẩy lên `clip-mv` = XONG, không làm Veo C19 nữa. Canva HẾT hạn mức AI tháng, mở lại 01/01 (UTC) → T2 C03 và OUTRO chưa làm, trả về cho Veo.
  - T1 xem trước D01–D06 (34,9 s) dựng xong, QC đạt, đã gửi Telegram. Cảnh kế cần: C06 (chưa có khung đạt).
  - GNN-001: 15 clip S01–S15 ở nhánh `clip-phim` (gnn001/). Bản nháp 81,5 s dựng bằng KENH_GANUNA/_tools/dung_gnn001v5.py (16:9 + 9:16, phụ đề, thoại edge-tts; chưa có nhạc nền). Có thêm clip S16–S21 thì chạy lại script là ra bản đầy đủ. Đã cắt bỏ: S01 sau 2,7 s (chuyển mờ), S14 sau 1,35 s (kem lơ lửng).
  - Khung S16–S21 chưa lên GitHub (script tìm trong GNN001_V5\khung không thấy) → cần tải từ Flow.
- **19/12 09:30–09:50 (phiên trực tiếp với An, Brave):**
  - Khung GNN-001 S16–S21: tải từ Flow (ảnh vẽ 14/12, 0 credit), xem lại đúng cảnh, lưu GNN001_V5/khung/ và đẩy lên `clip-phim` (gnn001/khung/, commit ebb097c). S19 là khung ĐẦU cảnh: Na đang đưa kem, Ga cúi xuống; động tác úp kem lên mặt phải nằm trong prompt Veo.
  - Veo T2 C03 (từ C03b): QC 9/10, đúng mặt/đồ, nhảy liền mạch, chỉ có Na. Đẩy `clip-mv/T2_C03.mp4` = XONG.
  - Veo OUTRO: QC 9/10, nháy mắt ~2 s đầu, vẫy tay đến ~6,5 s rồi hạ tay. Đẩy `clip-mv/OUTRO.mp4` = XONG (commit 8d09ce5).
  - Credit: dùng 20 (T2 10 + OUTRO 10 = 5 T1 + 5 T2). Flow trước 50, sau 30 (đọc trên trang), làm mới 21:33.
  - Lưu ý dựng: 2 clip dài 8,0 s, trong khi BẢNG DỰNG T2 để D03 8,5 s và D19 8,6 s → thiếu 0,5–0,6 s mỗi đoạn.
  - Chưa làm trong lượt này: dựng xem trước T1/T2 (dòng 7), Veo S16, Telegram.
- **19/12 09:45–10:20 (xưởng, Brave; dùng 30 credit, Flow còn 0, làm mới 21:33):**
  - Veo: GNN-001 S16 (lên `clip-phim`, GNN-001 đạt 16/21), T2 C04, T1 C10 (lên `clip-mv`). Cộng với phiên trực tiếp sáng nay là đủ 50 credit: T1 15, T2 25, GNN001 10, đúng hạn mức.
  - Hai cảnh khác lệnh 18/12 19:55, theo luật An 08:55 "cảnh xong thì làm cảnh kế": C05 (giao Wan) → T2 C04; C19 (Canva xong) → T1 C10. Chọn theo danh sách `chi_veo`.
  - **Giám đốc sửa BẢNG DỰNG T1, dòng D15:** đổi "Từ giây" của C10 từ 3.1 thành 0. Clip chỉ đúng ở 0–5 s (khoanh tay cúi chào); từ ~5 s hai bé buông tay, ~6 s Na chắp tay. D15 dài 4,9 s nên lấy từ giây 0 là vừa. D11 không phải sửa.
  - Khung: xong dòng 8–12 của lệnh, 14 khung đạt đã ở `clip-mv`. Lỗi: T2 C04b, C07, C09 có chữ Hán trên câu đối → sửa bằng lệnh "chỉ xoá chữ", đạt. Từ nay ghi thẳng vào prompt T2: `couplets and banner are PLAIN red paper with no writing at all`.
  - Lưới 14 khung đã gửi Telegram (tin 2772). Telegram Web: An không nhắn "dừng" hay chê khung.
  - **Có phiên khác dùng chung Flow cùng lúc** (~10:12–10:14): vẽ T1 C12, C13, C15, hết lượt Nano Banana 3 (Flow báo làm mới sau khoảng 24 giờ); C16, C17, C20 chưa vẽ. Xưởng không đụng, không ghi sổ thay. Cần chỉ để 1 phiên làm Flow mỗi lúc để tránh trùng credit.
  - Sự cố nhỏ: 09:53 xưởng gõ câu lệnh khi menu tài khoản còn mở, chữ chạy thành phím tắt của Flow (đổi bố cục, tắt chế độ tác nhân). Đã kiểm: thùng rác trống, không tải nhầm, không mất credit. Cách tránh: kiểm con trỏ nằm trong ô nhập rồi mới gõ.
  - Wan: chưa chạy mv-hf-wan vì hạn mức HF mở lại ~19:47; cron 21:41 tự lấy khung mới. T2 cần C05, T1 cần C06 trước để bản xem trước dài thêm.
  - Không tự nối lượt: hết credit, hết lượt ảnh.
- **19/12 10:05–10:30 (phiên trực tiếp với An) – An: "Tao cần MV hoàn chỉnh":**
  - Thêm khung T1 lên `clip-mv/khung/` (commit 882e995): C12, C13 (vẽ mới, QC 9/10), C15 (dùng lại khung C10 vì bản vẽ bị chắp tay), C16 (dùng khung M2 ông bà ngồi ghế), C20 (dùng khung C19 hai anh em nắm tay). T1 chỉ còn thiếu khung C17.
  - Hết lượt ảnh Nano Banana 3 lúc 10:11 (Flow báo làm mới sau khoảng 24 giờ) → C17 vẽ ngày 20/12.
  - Phiên này và xưởng PC bấm trùng T1 C10; clip của xưởng đã có trên `clip-mv`, lượt trùng không ra clip và Flow báo hoàn. Từ giờ phiên trực tiếp không bấm Veo khi xưởng đang chạy.
  - T1 còn thiếu 11 clip: C06, C07, C08, C09, C11, C12, C13, C15, C16, C17, C20.
- **19/12 10:23 (An quyết định):** "Dồn T1" → 100% credit Flow từ 21:33 tối nay cho T1 tới khi đủ clip; T2, GNN-001 tạm dừng credit. Thứ tự chi tiết: lenh-xuong.md mục 0. Dự kiến T1 trọn bài sớm nhất đêm 20/12 (ước tính, tuỳ số clip đạt QC).
- **19/12 10:37–11:10 (phiên trực tiếp với An – An: "làm trực tiếp"):** dùng Dreamina (tài khoản An đăng nhập sẵn trong Brave, 300 điểm miễn phí, nay còn 0) theo phép An 08:57.
  - 5 clip T1 đạt QC 9/10, đã lên `clip-mv`: C06, C08, C09, C12, C17. C17 dùng khung C09 nên không cần vẽ khung mới.
  - **Cả 5 clip còn logo "DreaminaAI" góc phải dưới.** Bỏ logo phải đăng ký gói trả phí và nhận điều khoản của Dreamina → chờ An quyết. Không tự xoá logo.
  - Kling: còn 6 điểm, video có logo → không dùng. HF ZeroGPU: còn 76 giây, không đủ 1 clip, mở lại ~19:47.
  - Cách đưa ảnh vào Dreamina: trang nhận kéo thả vào ô "Khung hình đầu"; gõ dài thì trình duyệt treo, chèn chữ một lần nhanh hơn. Brave hỏi nơi lưu khi tải → chép file .tmp ngay khi đủ dung lượng, trước khi hộp lưu đóng.
  - T1 còn thiếu 6 clip: C07, C11, C13, C15, C16, C20.
