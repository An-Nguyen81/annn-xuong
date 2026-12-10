# GaNuNa – TỰ LÀM KHÔNG CẦN CLAUDE (sổ tay cho An) – bản 1.0, 10/12/2026
Mục tiêu: khi không có Claude/hệ thống tự động, An vẫn làm được 1 tập 60–120s trong ~2 giờ, chỉ bằng điện thoại hoặc máy tính, công cụ miễn phí.
Tài liệu gốc cần mở sẵn: SERIES_BIBLE.md (nhân vật, bối cảnh), NOI_DUNG_XUYEN_SUOT.md (ý tập, khuôn kịch bản), QC_THANH_PHAM.md (kiểm trước khi đăng).
Ảnh chuẩn: Na `NHAN_VAT/na_nu_goc.png` · Ga https://res.cloudinary.com/riuukp0q/image/upload/v1796888047/ganuna/ga_v1.png · Làng https://res.cloudinary.com/riuukp0q/image/upload/v1796889586/ganuna/boi_canh_lang_v1.png · phụ: Mực, Bự (DANH_BA_NHAN_VAT.md). Tải hết về 1 thư mục "GaNuNa_ANH_CHUAN" trên điện thoại + máy.

## Bộ công cụ (miễn phí, tài khoản của An)
| Việc | Công cụ | Ở đâu | Ghi chú |
|---|---|---|---|
| Viết kịch bản | Gemini (app/gemini.google.com) hoặc ChatGPT | điện thoại/web | Dán khuôn kịch bản ở dưới |
| Tạo ảnh từng cảnh giữ nhân vật | Gemini (tạo ảnh, đính kèm ảnh chuẩn) | app Gemini | Mỗi cảnh 1 ảnh khung đầu |
| Biến ảnh thành clip | Google Flow (labs.google/flow – Veo, ~5 clip 8s/ngày free) + Kling (klingai.com/app – ~6 clip 5s/ngày free) | web/app | Dùng "ảnh → video", đính kèm ảnh khung |
| Nhạc nền | acemusic.ai (ACE-Step) hoặc thư viện nhạc CapCut (bản thương mại) | web/app | Nhạc vui ukulele/xylophone, không lời |
| Ghép, tiếng động, chữ, logo | CapCut (máy tính hoặc điện thoại) | app | Thư viện "Âm thanh hiệu ứng": boing, bụp, trượt, cười trẻ con |
| Đăng + hẹn giờ | Meta Business Suite (Facebook), TikTok Studio, YouTube Studio | web/app | Bật nhãn AI |

## Quy trình 7 bước (≈ 2 giờ/tập)
1. **Chọn ý (5')** – lấy 1 ý trong NOI_DUNG_XUYEN_SUOT.md / SERIES_BIBLE.md mục 3.
2. **Kịch bản (10')** – mở Gemini, dán Prompt 1 → nhận 8–10 shot.
3. **Ảnh khung (30')** – mỗi shot: Gemini + đính kèm ảnh Na/Ga/Làng → Prompt 2. Ảnh nào sai mặt/áo → tạo lại.
4. **Clip (40')** – Flow hoặc Kling: tải ảnh khung lên → Prompt 3 (chuyển động) → 5–8s/clip. Ưu tiên shot quan trọng (hook, Ga doạ, Na troll) cho Flow (đẹp nhất), shot phụ cho Kling.
5. **Ghép (25')** – CapCut: tỉ lệ 9:16, nền đen, clip 16:9 ở giữa (hoặc full 9:16). Cắt mỗi cảnh còn 1,5–3s. Chèn tiếng động từng cú té/va. Nhạc nền nhỏ hơn tiếng động. Câu tâm trạng ở trên (chữ trắng viền đen), logo GaNuNa góc dưới.
6. **QC (5')** – xem lại 2 lần (1 lần TẮT TIẾNG): đủ 4 nhịp? mặt Na/Ga đúng? tay chân lỗi? chữ đúng chính tả? → theo QC_THANH_PHAM.md mục B, C.
7. **Đăng (5')** – xuất 1080×1920; Facebook Reels + TikTok + YouTube Shorts; tiêu đề "GaNuNa #<số> | <tình huống> 😂"; caption có 1 câu hỏi; bật nhãn AI; hẹn 11:30 hoặc 19:30.

## Prompt 1 – Kịch bản (dán vào Gemini)
```
Bạn là biên kịch phim hoạt hình hài không lời, kiểu các kênh 3D triệu view.
Nhân vật: Na (bé gái 3 tuổi, cực quậy, hay troll anh) và Ga (anh trai 8 tuổi, mũm mĩm, cục súc với cả thế giới nhưng hiền như cục bột với em, luôn bảo vệ em).
Bối cảnh: làng quê ven biển miền Bắc Việt Nam (ruộng lúa, vườn ổi chuối, bãi biển có thuyền thúng, chợ cá).
Ý tập: <dán ý tập>
Viết 8–10 shot, mỗi shot 1 dòng: [shot số] cảnh – ai làm gì với đồ vật gì – hậu quả – cận mặt phản ứng của ai – tiếng động.
Bắt buộc 4 nhịp: Na quậy → Ga doạ cả thế giới (mặt sát khí) → Ga quay sang hiền với em → Na troll anh bất ngờ ở cuối. Không lời thoại, không bạo lực thật.
Cuối cùng cho 1 câu tâm trạng cho người lớn (dưới 10 chữ) và 1 caption có câu hỏi.
```

## Prompt 2 – Ảnh khung (Gemini, đính kèm ảnh chuẩn)
```
Giữ đúng 100% nhân vật trong ảnh đính kèm (khuôn mặt, tóc, quần áo, tỉ lệ: Na cao tới thắt lưng Ga).
Phong cách 3D hoạt hình kiểu Pixar, nắng chiều vàng ấm, độ sâu trường ảnh.
Cảnh: <mô tả shot>. Bối cảnh: <khu trong làng>. Khung 16:9 (hoặc 9:16). Biểu cảm cường điệu, hài hước. Không chữ, không logo.
```

## Prompt 3 – Chuyển động (Flow/Kling)
```
<ai> <hành động chính> , exaggerated cartoon physics, squash and stretch, expressive face, camera <đẩy vào / lia theo / rung nhẹ>, 3D Pixar style, no text.
```
Mẹo: mỗi clip CHỈ 1 hành động; cần 2 hành động thì tạo 2 clip. Giữ nguyên ảnh khung để mặt không đổi.

## Khi hết lượt miễn phí
- Đổi sang công cụ còn lượt (Flow → Kling → Dreamina) trong cùng ngày, không lập thêm tài khoản để lách hạn mức.
- Tập chưa đủ clip → làm bản ảnh tĩnh + zoom (CapCut "Keyframe") cho shot phụ; shot chính vẫn là clip.
- Nâng cấp khi đã có thu nhập: 1 gói trả phí (Flow/Kling) đủ 2 tập/ngày.

## Hệ thống đang chạy giúp An (khi có)
GitHub annn-xuong tự viết kịch bản, ghép, QC, gửi Telegram "duyet <mã>". Không có hệ thống → làm theo sổ tay này; mọi file nằm trong `KENH_GANUNA/` (tải zip từ github.com/An-Nguyen81/annn-xuong).
