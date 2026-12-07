# KẾ HOẠCH VẬN HÀNH 2 KÊNH MMO – ANNN
Phiên bản 1.1 · 2026-12-03 (nhạc 4–5 phút · phim có phiếu yêu cầu · dự án Bắt cóc trẻ em · gắn công cụ) · Chủ sở hữu: An · Trạng thái: chờ An duyệt

> Nguyên tắc gốc: **dùng AI tạo cái mới theo công thức của nội dung đang hot – lấy CẤU TRÚC, không lấy NỘI DUNG.**
> Được học: nhịp, độ dài, kiểu hook, cấu trúc bài, màu sắc, nhịp dựng.
> Không lấy: giai điệu, lời, nhân vật, tên, thumbnail, cảnh quay của người khác.

**Giả định thị trường (An đổi được):**
- Kênh 1 – Nhạc thiếu nhi: bản gốc **tiếng Anh** (thị trường toàn cầu), làm thêm bản **tiếng Việt** dùng lại hình.
- Kênh 2 – Phim ngắn: **ít thoại / không thoại**, kể bằng hình + nhạc + phụ đề, để chạy được nhiều nước.

---

## 1. PHÂN VAI – AI LÀM GÌ

Máy hiện chỉ chạy 2 agent (`main`, `research`). Các "vai" dưới đây là **SOP mà agent đọc rồi đóng vai**, không phải agent riêng.

| # | Vai | Ai làm | Việc chính | Đầu ra |
|---|---|---|---|---|
| 1 | **Trinh sát Trend** | agent `research` | Quét video hot mỗi ngày, phân tích công thức | `IDEAS/trend-YYYY-MM-DD.md` |
| 2 | **Học giả Nhạc lý** | agent `research` (1 lần + cập nhật tháng) | Soạn Sổ tay nhạc lý thiếu nhi | `02_KNOWLEDGE_OS/SOP/SO_TAY_NHAC_LY_THIEU_NHI.md` |
| 3 | **Nhạc sĩ** | agent `main` | Viết lời + bản mô tả giai điệu (key, tempo, cấu trúc) + prompt nhạc AI | `SCRIPTS/<mã-video>-song.md` |
| 4 | **Biên kịch** | agent `main` | Kịch bản phim ngắn theo khung 5 nhịp | `SCRIPTS/<mã-video>-script.md` |
| 5 | **Đạo diễn hình** | agent `main` | Storyboard + prompt ảnh/video từng cảnh, giữ đúng nhân vật | `SCRIPTS/<mã-video>-storyboard.md` |
| 6 | **Sản xuất** | **An** + công cụ (nhạc AI, ảnh/video AI, Video AI Director, CapCut) | Tạo nhạc, hình, giọng, dựng | `PRODUCTION/<mã-video>/` |
| 7 | **Phụ đề & Bản địa hoá** | agent `main` | File SRT EN/VI, chữ karaoke, bản dịch | `PRODUCTION/<mã-video>/*.srt` |
| 8 | **Kiểm định (QC)** | agent `main` | Chạy checklist mục 7, chấm điểm | `PRODUCTION/<mã-video>/QC.md` |
| 9 | **Phát hành** | agent `main` soạn · **An duyệt + đăng** | Tiêu đề, mô tả, tag, thumbnail brief, giờ đăng | `PUBLISHED/<mã-video>.md` |
| 10 | **Phân tích** | agent `research` (Chủ nhật) | Đọc số liệu tuần, giữ/bỏ/nhân bản | `07_REPORTS/WEEKLY/kenh-YYYY-Www.md` |
| 11 | **Thợ săn Mega-hit** | agent `research` (thứ 2, 4, 6) | Tìm kênh và video **100 triệu – tỷ view**, mổ xẻ, so sánh, rút "nguyên lý thành công" | `02_KNOWLEDGE_OS/RESEARCH/MEGAHIT/` (thư viện) |
| 12 | **Phòng Sáng tạo** | agent `main` (mỗi sáng sau 08:00) | Từ thư viện Mega-hit + trend: nghĩ ra format mới, kịch bản mới, câu từ mới, bài hát mới | `IDEAS/sang-tao-YYYY-MM-DD.md` |

**An chỉ làm 3 việc:** chọn ý tưởng (sáng) · sản xuất phần cần công cụ ngoài · duyệt + đăng (chiều). Khoảng 60–90 phút/ngày.

---

## 2. LỊCH LÀM VIỆC HẰNG NGÀY (giờ VN)

| Giờ | Ai | Việc | Cấp GateGuard |
|---|---|---|---|
| 06:00 | research | Quét trend 2 kênh → báo cáo top 10 + 3 ý tưởng đề xuất mỗi kênh | L1 |
| 07:00 (T2, T4, T6) | research | Săn 5 video mega-hit, mổ xẻ vào thư viện; thứ 6 cập nhật Nguyên lý chung | L1 |
| 07:30 | main | Phòng Sáng tạo: 3 ý tưởng mới/kênh (trend + mega-hit) | L1 |
| 08:00 | **An** | Đọc báo cáo trend + ý tưởng sáng tạo (10 phút), chọn: trả lời "chọn K1-2, K2-1" | – |
| 08:30 | main | Viết lời/kịch bản + storyboard + prompt cho ý tưởng được chọn | L1 |
| 10:00 | **An** | Sản xuất: tạo nhạc, hình, giọng; dựng bằng Video AI Director/CapCut | – |
| 14:00 | main | Phụ đề EN/VI, metadata, thumbnail brief, chạy QC | L1–L2 |
| 16:30 | **An** | Xem bản cuối + QC, trả lời "duyệt" hoặc sửa | – |
| 18:00–20:00 | **An** | Đăng / hẹn giờ trên YouTube Studio (main nhắc giờ vàng theo số liệu) | L3 |
| Chủ nhật 20:00 | research | Báo cáo tuần + đề xuất tuần sau | L1 |
| Ngày 1 hằng tháng | research | Cập nhật Sổ tay nhạc lý + Công thức phim ngắn từ số liệu thật | L1 |

**Sản lượng giai đoạn 1 (4 tuần đầu) – chất lượng trước, số lượng sau:**
- Kênh nhạc thiếu nhi: **2 bài/tuần, mỗi bài 4–5 phút** (ngang 16:9), cắt thêm **4 Shorts/tuần** từ chính bài đó.
- Kênh phim ngắn: theo dự án. Dự án 1 "Bắt cóc trẻ em": số tập và thời lượng do An chốt trong Phiếu yêu cầu (mục 5.0).
- Tháng 2 trở đi tăng sản lượng theo số liệu (mục 9).

---

## 3. TRINH SÁT TREND – TIÊU CHUẨN

**Nguồn quét:** YouTube (tab Thịnh hành, Shorts, tìm theo từ khoá), YouTube Kids, TikTok, kênh top của từng ngách. Ghi lại link + ngày.

**Lọc "đang hot thật":**
- Video đăng ≤ 30 ngày, view tăng nhanh so với số sub của kênh (view/sub ≥ 3 là tín hiệu tốt).
- Từ ≥ 3 kênh khác nhau cùng làm 1 công thức → đó là **trend**, không phải may mắn.

**Mỗi video hot phải mổ xẻ ra "công thức" (không chép nội dung):**
| Mục | Ghi gì |
|---|---|
| Hook | 3 giây đầu có gì (âm thanh, hình, câu hỏi) |
| Độ dài & nhịp | Tổng thời lượng, số cảnh, giây/cảnh |
| Cấu trúc | Bài hát: intro–verse–chorus…; Phim: 5 nhịp mục 5 |
| Âm nhạc | Tempo ước lượng, vui/buồn, nhạc cụ chính |
| Hình | Phong cách (3D/2D/đất sét…), bảng màu |
| Tiêu đề/Thumbnail | Cấu trúc tiêu đề, yếu tố chính trên thumbnail |
| Vì sao hot | 1–2 câu giả thuyết |
| **Biến thể của mình** | Cùng công thức nhưng nhân vật/chủ đề/lời **của ANNN** |

**Báo cáo 06:00 gồm:** top 10 công thức (mỗi kênh 5) · 3 ý tưởng đề xuất/kênh đã gắn mã (K1-1, K1-2, K1-3, K2-1…) · 1 dòng cảnh báo nếu trend dính bản quyền/nhạy cảm.

---

## 3B. THỢ SĂN MEGA-HIT & PHÒNG SÁNG TẠO

Trend (mục 3) cho biết **cái gì đang lên tuần này**. Mega-hit cho biết **cái gì đã chứng minh hút hàng trăm triệu – tỷ view qua nhiều năm**. Hai nguồn này kết hợp lại để sinh ý tưởng mới.

### 3B.1 Thợ săn Mega-hit (research – thứ 2, 4, 6)
**Tìm gì:**
- Kênh nhạc thiếu nhi và kênh phim ngắn lớn nhất thế giới và Việt Nam: số sub, tổng view, số video, tần suất đăng.
- Video **≥ 100 triệu view**, đặc biệt **≥ 1 tỷ view**, trong 2 ngách.
- Mỗi lần săn: 5 video mới vào thư viện. Mục tiêu tháng đầu là thư viện 50 video.

**Phiếu mổ xẻ mỗi video** (`MEGAHIT/<ten-kenh>-<ten-video>.md`):
| Mục | Ghi gì |
|---|---|
| Số liệu | View, ngày đăng, thời lượng, kênh, link (ghi ngày lấy số) |
| Hook 3s | Chính xác cái gì xuất hiện đầu tiên |
| Cấu trúc | Bài hát: thứ tự đoạn, số lần lặp điệp khúc · Phim: diễn biến từng nhịp |
| Âm nhạc | Tempo, giọng trưởng/thứ, nhạc cụ, kiểu giọng hát |
| Câu chữ | Kiểu câu, số âm tiết, từ khoá lặp, vần, câu gọi trẻ tham gia |
| Hình | Phong cách, màu, nhịp cắt cảnh (giây/cảnh) |
| Tâm lý | Vì sao trẻ/khán giả xem lại: lặp, bất ngờ, nhận ra mình, cảm xúc |
| Nguyên lý rút ra | 3–5 nguyên lý **dùng được cho nội dung khác** |

**So sánh** (mỗi thứ 6): bảng đối chiếu các video cùng loại → nguyên lý nào xuất hiện ở ≥ 3 video tỷ view thì đưa vào `MEGAHIT/NGUYEN_LY_CHUNG.md` (danh sách nguyên lý đã kiểm chứng).

### 3B.2 Phòng Sáng tạo (main – mỗi sáng)
**Đầu vào:** `NGUYEN_LY_CHUNG.md` + báo cáo trend hôm nay + ý tưởng An chọn.

**Phương pháp nghĩ ý tưởng mới (bắt buộc dùng ít nhất 2 cách mỗi lần):**
1. **Ghép chéo:** nguyên lý của video A + chủ đề của video B + nhân vật ANNN.
2. **Đổi bối cảnh:** công thức đã chứng minh, đặt vào văn hoá/mùa/lễ Việt Nam hoặc chủ đề chưa ai làm.
3. **Đảo ngược:** lấy kết cục quen thuộc rồi đảo (nhân vật nhỏ thắng, bài học ngược).
4. **Nối series:** biến ý tưởng thành chuỗi 5–10 tập/bài cùng khung.
5. **Câu chữ mới:** viết 10 câu hook/điệp khúc khác nhau → chọn 3 câu hay nhất theo tiêu chí: ngắn, có vần, dễ hát theo, gợi hình.

**Đầu ra mỗi sáng** (`IDEAS/sang-tao-YYYY-MM-DD.md`):
- 3 ý tưởng/kênh, mỗi ý tưởng có: tên · nguyên lý mega-hit dùng · điểm mới khác bản gốc · 3 câu hook/điệp khúc mẫu.
- Kênh nhạc: kèm phác thảo bài hát (chủ đề, key, tempo, cấu trúc, lời điệp khúc).
- Kênh phim: kèm logline 1 câu + twist.

**Luật chống sao chép:** mỗi ý tưởng phải ghi rõ **"khác bản gốc ở đâu"**. Nếu không chỉ ra được ít nhất 3 điểm khác thì loại ý tưởng đó.

---

## 4. KÊNH 1 – NHẠC THIẾU NHI

### 4.1 Định vị
- Đối tượng: trẻ 2–6 tuổi (và phụ huynh chọn video).
- **Linh vật riêng** (1 nhóm 2–4 nhân vật cố định, tên + tính cách + màu riêng). Đây là "chữ ký" chống bị coi là nội dung lặp lại.
- Chủ đề xoay vòng: thói quen (đánh răng, ngủ, ăn rau) · học (số, chữ, màu, con vật) · cảm xúc · mùa/lễ.

### 4.2 Sổ tay nhạc lý thiếu nhi (vai Học giả Nhạc lý soạn chi tiết, đây là tiêu chuẩn khởi điểm)
| Yếu tố | Tiêu chuẩn |
|---|---|
| Giọng (key) | Trưởng (C, D, F, G major). Không dùng giọng thứ trừ bài ru ngủ |
| Tempo | Bài vui/vận động 110–130 BPM · bài học 95–110 BPM · ru ngủ 60–75 BPM |
| Nhịp | 4/4 là chính; 3/4 cho bài ru |
| Âm vực giai điệu | Trong khoảng 1 quãng tám, quanh C4–A4 (vừa giọng trẻ hát theo) |
| Bước nhạc | Chủ yếu bước liền bậc, nhảy tối đa quãng 5 |
| Hoà âm | I – IV – V – I (có thể thêm vi). Đơn giản, dễ đoán |
| Cấu trúc (4–5 phút) | Intro 8 nhịp → Verse 1 → Chorus → Verse 2 → Chorus → Đoạn vận động/đếm (Bridge) → Verse 3 → Chorus → Chorus cuối nâng tông +1 → Outro vẫy tay chào. Có thể nối 2 lần toàn bài với nhân vật/động tác mới để đủ 4–5 phút |
| Hook | Điệp khúc xuất hiện trong 15 giây đầu; lặp từ khoá 3–4 lần |
| Lời | Câu ngắn 4–7 âm tiết, vần cuối câu, từ vựng cơ bản, có động tác để trẻ làm theo |
| Độ dài | **Bài đầy đủ 4–5 phút** (bản chính, ngang 16:9) · Shorts 30–60 giây cắt từ điệp khúc để kéo người xem về bản chính |
| Nhạc cụ | Ukulele, xylophone, piano sáng, trống nhẹ, tiếng động vui (pop, boing) |
| Giọng hát | Trong, rõ chữ, vui; phát âm chậm; có bè trẻ em ở điệp khúc |

**Bài dân gian hết bản quyền** (Twinkle Twinkle, Old MacDonald, Wheels on the Bus…) được phép dùng **giai điệu gốc**, nhưng phối, lời mới, hình, nhân vật phải là của ANNN. Bài còn bản quyền: **không** dùng giai điệu.

### 4.3 Hình ảnh
- Phong cách cố định (chọn 1: 3D bo tròn / 2D phẳng màu tươi). Màu bão hoà cao, nền đơn giản, không nhấp nháy mạnh.
- Mỗi cảnh 2–4 giây, chuyển cảnh theo nhịp nhạc.
- Không có cảnh nguy hiểm trẻ có thể bắt chước, không doạ, không dạy sai.

### 4.4 Phụ đề kênh 1
- **Chữ karaoke tô từng từ** theo nhạc, cỡ lớn, font tròn dễ đọc, viền dày, tương phản cao.
- Tối đa 2 dòng, ≤ 32 ký tự/dòng, đặt 1/3 dưới, không che mặt nhân vật.
- Bản ngang: upload kèm file SRT EN + VI. Bản Shorts: phụ đề gắn cứng (burn-in).

### 4.5 Thiết lập YouTube bắt buộc
- Đặt **"Made for Kids"** cho kênh/video. Hệ quả: tắt quảng cáo cá nhân hoá, tắt bình luận, tắt end screen/thẻ; RPM thấp (thường $1–3) nhưng được lên YouTube Kids.
- Thu nhập nên tính thêm nguồn ngoài quảng cáo về sau (bán bài hát/ebook tô màu, cấp phép nhạc) – chưa làm ở giai đoạn 1.

---

## 5. KÊNH 2 – PHIM NGẮN

### 5.0 Phiếu yêu cầu nội dung xuyên suốt (bắt buộc trước mỗi dự án phim)
Agent `main` **không được viết kịch bản** khi chưa có phiếu này do An trả lời. Phiếu gồm:
1. Mục đích & thông điệp xuyên suốt (người xem phải nhớ điều gì sau series)
2. Khán giả chính (phụ huynh / trẻ / người lớn nói chung)
3. Thời lượng mỗi tập, số tập, khung hình (dọc/ngang)
4. Phong cách hình (hoạt hình 3D/2D, ảnh AI tả thực…), không khí (kịch tính/ấm áp)
5. Ngôn ngữ, giọng lồng tiếng, phụ đề
6. Nhân vật xuyên suốt (tên, tuổi, tính cách), bối cảnh (thành phố, trường, khu chợ…)
7. Kết mỗi tập (an toàn + bài học / để mở) và lời nhắn cuối tập
8. Điều cấm (cảnh không được có), mốc thời gian ra tập 1

Sau khi An trả lời → main viết **Series Bible** (`SCRIPTS/<du-an>/SERIES_BIBLE.md`) → An duyệt → mới viết kịch bản từng tập.

### 5.1 Định vị
- Phim có **cốt truyện đầy đủ** (mở – thắt – cao trào – giải quyết – thông điệp), **1 dàn nhân vật cố định** (series). Thời lượng theo phiếu yêu cầu của từng dự án; có thể cắt bản Shorts 45–90s làm trailer.
- Thể loại ưu tiên theo trend (Trinh sát chọn): hài tình huống · cảm động gia đình · bí ẩn/twist · bài học đời sống.
- Không làm nội dung gây sốc, ghê rợn, khai thác trẻ em (YouTube cắt kiếm tiền nhóm nội dung gây khó chịu).

### 5.2 Khung kịch bản 5 nhịp
| Nhịp | Thời gian | Nội dung |
|---|---|---|
| 1. Hook | 0–3s | Hình/âm gây tò mò ngay, không giới thiệu |
| 2. Tình huống | 3–15s | Ai, muốn gì, vấn đề gì |
| 3. Leo thang | 15–45s | 2–3 diễn biến, mỗi cảnh 2–4s |
| 4. Twist / cao trào | 45–70s | Bất ngờ hoặc chạm cảm xúc |
| 5. Kết + móc tập sau | 70–90s | 1 câu/hình khiến muốn xem tiếp |

### 5.3 Âm thanh
- Nhạc nền theo cảm xúc từng nhịp (đổi nhạc ở twist). Nhạc từ thư viện miễn phí bản quyền (YouTube Audio Library) hoặc nhạc AI có quyền thương mại.
- Hiệu ứng âm thanh ở mỗi điểm chuyển. Giọng thoại (nếu có) ngắn, rõ.

### 5.4 Phụ đề kênh 2
- Phụ đề gắn cứng, **3–5 chữ/lần hiện**, chữ trắng viền đen, từ khoá tô màu.
- Đặt giữa–dưới khung dọc, tránh vùng nút của Shorts (mép phải và 1/5 dưới).
- Có bản EN + VI (đăng 2 bản hoặc upload SRT tuỳ kênh).

### 5.5 Dự án 1 – Series "Bắt cóc trẻ em" (phòng chống)
- **Hướng nội dung:** phim **phòng ngừa** – giúp phụ huynh và trẻ nhận ra tình huống nguy hiểm và biết cách phản ứng đúng. Trọng tâm là **phản ứng đúng của trẻ và người lớn** (từ chối, chạy về chỗ đông người, hét to, tìm người tin cậy, mật khẩu gia đình), không phải kẻ xấu.
- **Luật nội dung riêng:**
  - Mánh khoé kẻ xấu chỉ thể hiện ở mức nhận diện chung (người lạ cho quà, nói quen bố mẹ, nhờ giúp đỡ…), **không** mô tả chi tiết thành "kịch bản dụ dỗ" hay cách thực hiện.
  - Không cảnh bạo lực, trói, đánh, doạ nạt chi tiết; không ảnh tả thực trẻ em bị hại. Ưu tiên **hoạt hình**.
  - Mỗi tập kết thúc **trẻ an toàn** + 3 điều cần nhớ + khung "Ba mẹ nên dạy con".
  - Khán giả là phụ huynh → **không** đặt "Made for Kids".
- **Lưu ý kiếm tiền:** YouTube vẫn không cho kiếm tiền đầy đủ với nội dung tập trung vào xâm hại trẻ em, nên tập nào nhấn vào phần hại sẽ dễ bị giới hạn quảng cáo. Kể theo hướng "nhận diện → phản ứng đúng → an toàn" thì an toàn hơn.
- **Trạng thái:** chờ An trả lời Phiếu yêu cầu (5.0) → Series Bible → kịch bản tập 1.
- Thư mục: `KENH_PHIM_NGAN/SCRIPTS/BAT_COC_TRE_EM/`

---

## 6. CÔNG CỤ SẢN XUẤT

**Đã có sẵn và đã gắn (kiểm tra 2026-12-03):**
| Việc | Công cụ | Trạng thái |
|---|---|---|
| Viết lời, kịch bản, storyboard, SRT, metadata | OpenClaw `main` + `research` | ✅ chạy |
| Dựng timeline, chèn video/ảnh/nhạc/chữ, cắt ghép | **CapCut MCP** (Claude điều khiển trực tiếp bản nháp CapCut trên máy) | ✅ kết nối được, thấy 3 bản nháp |
| Pipeline video tự động: kịch bản → scene JSON → giọng/nhạc/SFX → Remotion → MP4 | **Video AI Director** `D:\AI-OS\video-ai-director` | ✅ có sẵn; giọng đọc offline Piper, nhạc/SFX tạo bằng code, không cần API key. Cần thêm domain "phim-ngan" |
| Ảnh nhân vật, ảnh cảnh, thumbnail | **Canva** (tạo ảnh AI, thiết kế, xuất) | ✅ đã kết nối với Claude |

**Cần An duyệt chi phí (L4) nếu muốn chất lượng cao hơn:**
| Việc | Công cụ đề xuất | Vì sao |
|---|---|---|
| Nhạc thiếu nhi 4–5 phút có giọng hát | Công cụ nhạc AI (vd Suno, **gói trả phí có quyền thương mại**) | Nhạc tổng hợp bằng code chỉ đủ làm nhạc nền, không hát được |
| Giọng lồng tiếng tự nhiên tiếng Việt/Anh | Công cụ giọng AI (vd ElevenLabs) | Piper offline nghe máy hơn, đủ để làm bản thử |
| Cảnh động (video AI) | Công cụ video AI | Bản đầu có thể làm bằng ảnh tĩnh + chuyển động máy quay trong Remotion/CapCut |

**Quy trình gắn công cụ cho 1 tập phim:** kịch bản (main) → storyboard + prompt ảnh → ảnh nhân vật/cảnh (Canva) → giọng + nhạc (Video AI Director/Piper, hoặc công cụ trả phí nếu được duyệt) → dựng (Video AI Director render MP4, hoặc CapCut MCP ghép timeline) → phụ đề → QC → An duyệt.

Mọi chi phí công cụ mới: **An duyệt trước** (L4).

---

## 7. CHECKLIST QC TRƯỚC KHI ĐĂNG (bắt buộc đạt hết)

**Nguyên bản – chống "nội dung lặp lại / làm hàng loạt":**
- [ ] Nhân vật, lời, kịch bản là của ANNN; không trùng giai điệu bài còn bản quyền.
- [ ] Video này khác video trước ở ít nhất 3 điểm: chủ đề, cảnh, giai điệu/kịch bản, nhân vật phụ.
- [ ] Không phải chỉ thay chữ trên cùng một template.

**Pháp lý & chính sách:**
- [ ] Nhạc/hình có quyền thương mại (ghi nguồn vào `QC.md`).
- [ ] Bật nhãn nội dung AI ("Altered or synthetic content") khi cảnh trông như người/sự việc thật.
- [ ] Kênh 1: đã đặt Made for Kids. Kênh 2: không nhắm trẻ em.
- [ ] Không bạo lực, doạ, nguy hiểm, nội dung người lớn; không dạy sai kiến thức.

**Chất lượng:**
- [ ] Hook trong 3 giây đầu.
- [ ] Âm lượng đều, không rè; lời hát nghe rõ.
- [ ] Phụ đề khớp thời gian, không lỗi chính tả, không che vùng nút.
- [ ] Thumbnail rõ ở cỡ nhỏ.

Điểm: đạt hết = **ĐĂNG ĐƯỢC** · thiếu 1 mục nhóm Nguyên bản hoặc Pháp lý = **CHẶN**.

---

## 8. QUY TRÌNH ĐĂNG

1. main soạn `PUBLISHED/<mã-video>.md`: 3 phương án tiêu đề (≤ 60 ký tự, từ khoá đầu câu) · mô tả (2 dòng đầu chứa từ khoá) · 5–10 tag · 3 hashtag · thumbnail brief · giờ đăng đề xuất · playlist.
2. An duyệt → đăng hoặc hẹn giờ trên YouTube Studio. (Agent **không** đăng – L3.)
3. Sau khi đăng: dán link vào file, research theo dõi số liệu 48h.

**Giờ đăng mặc định** (sau 4 tuần đổi theo Analytics):
- Kênh 1 (quốc tế): 06:00–08:00 sáng VN (tối hôm trước ở Mỹ) hoặc theo giờ khán giả chính.
- Bản tiếng Việt / Kênh 2: 18:00–20:00.

---

## 9. ĐO LƯỜNG & QUY TẮC GIỮ/BỎ

| Chỉ số | Mục tiêu giai đoạn 1 |
|---|---|
| CTR thumbnail (video dài) | ≥ 4% |
| Tỷ lệ xem hết (Shorts) | ≥ 70% |
| Thời lượng xem trung bình (video dài) | ≥ 50% |
| Lượt xem 48h | so với trung bình kênh |

**Quy tắc tuần:**
- Video top 20% → **nhân bản công thức**: làm tiếp 2 biến thể (chủ đề mới, cùng cấu trúc).
- Video dưới mức 3 lần liên tiếp cùng công thức → **bỏ công thức** đó.
- Ghi bài học vào `02_KNOWLEDGE_OS/PROPOSALS/` để cập nhật SOP (An duyệt).

---

## 10. CẤU TRÚC THƯ MỤC

```
03_BUSINESS_UNITS/MEDIA_MARKETING/
├── KE_HOACH_2_KENH_MMO.md        ← file này
├── KENH_NHAC_THIEU_NHI/
│   ├── IDEAS/  SCRIPTS/  PRODUCTION/  PUBLISHED/
│   └── NHAN_VAT.md               ← bảng linh vật (An duyệt)
└── KENH_PHIM_NGAN/
    ├── IDEAS/  SCRIPTS/  PRODUCTION/  PUBLISHED/
    └── NHAN_VAT.md               ← dàn nhân vật series
```

Thư viện mega-hit dùng chung 2 kênh: `02_KNOWLEDGE_OS/RESEARCH/MEGAHIT/` (phiếu mổ xẻ + `NGUYEN_LY_CHUNG.md`).

Mã video: `K1-YYMMDD-01` (kênh nhạc), `K2-YYMMDD-01` (kênh phim).

---

## 11. VIỆC TUẦN ĐẦU

| Ngày | Việc | Ai |
|---|---|---|
| 1 | Soạn Sổ tay nhạc lý thiếu nhi + Công thức phim ngắn từ 20 video hot | research |
| 1–3 | Săn 20 video mega-hit đầu tiên (10/kênh), viết Nguyên lý chung bản 1 | research |
| 1 | Chốt tên kênh, ngôn ngữ, phong cách hình | **An** |
| 2 | Thiết kế linh vật kênh 1 + dàn nhân vật kênh 2 (bảng nhân vật) | main + An |
| 2 | Tạo template CapCut + bộ phụ đề cho 2 kênh | An |
| 3–4 | Sản xuất 2 bài + 3 tập thử; chạy QC | cả nhóm |
| 5 | Đăng đợt đầu | **An** |
| 7 | Báo cáo tuần đầu | research |
