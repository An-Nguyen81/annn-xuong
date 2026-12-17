# MV_FLOW_LICH – T2 TT-20261217-2 "Múa Lân Tùng Tùng Cheng cùng Na và Ga" (Giám đốc MMO viết 17/12/2026 20:00 VN)
Nguồn: storyboard.md + DUYET.md (17/12, bản nhạc A – lời chưa rõ → karaoke BẮT BUỘC, chữ to) + TET_2027.md mục 4/4b. Nhạc V2 chỉ thay khi An sửa DUYET.md → khi đó canh lại thời gian dựng.
Credit: 1 clip Veo 3.1 Lite 8s = 10 credit.

## KHOÁ (dán đầu MỌI prompt ảnh & Veo của T2)
`Pixar-quality 3D animated film, consistent characters from the project references. Na: 3-year-old girl, brown bangs, two small pigtails with pink ties, big brown eyes, chubby cheeks, WHITE dress with small PURPLE flowers and purple trim, cream sandals; when dancing she wears a small handmade red-and-gold paper lion-dance head (big round eyes, fluffy gold fringe) that shows her face underneath. Ga: chubby 8-year-old boy, spiky black hair, narrow eyes, YELLOW tank top with big black number 8, light-blue denim shorts, camo slides, whistle on neck, small red drum with two drumsticks. Setting: brick-tiled front yard of a northern Vietnamese coastal village house on the afternoon of Lunar New Year's Eve, red couplets on the door, red lanterns hanging on the porch, kumquat tree in pot. Warm afternoon sun from the LEFT. Cinematic, red-gold palette, no text, no logos.`
(T2 giữ đồ chuẩn của Na–Ga, chỉ thêm đầu lân giấy + trống → không cần khung mẫu trang phục.)
Veo thêm cuối prompt: `bouncy dance motion on the beat, mouth moving as if singing a happy children's song, clear simple gesture, eye-level camera, no speech, soft ambient sound only, hands with five fingers, no deformation.`

## Bước 0 – khung mẫu (xưởng tự QC ≥ 9/10)
| T2-M1 | ảnh | Na đội đầu lân giấy (thấy rõ mặt Na) + Ga cầm trống con, toàn thân giữa sân | đầu lân là đồ chơi giấy nhỏ, không che mặt; trống đỏ; đúng áo |

## Cảnh → công cụ
| Cảnh | Thời gian | Nội dung | Công cụ | Ghi chú prompt cảnh |
|---|---|---|---|---|
| C01 | 0:00–0:06 | Đầu lân bật lên sau chậu quất, lộ mặt Na cười (hook) | **Veo** | close-up: the paper lion head pops up from behind the kumquat pot, revealing Na's laughing face |
| C02 | 0:06–0:12 | Ga gõ trống "tùng tùng cheng", mặt nghiêm | **Veo** | Ga beats the small drum with a funny serious boss face |
| C03 | 0:12–0:19 | Na đội lân nhảy nhún giữa sân | **Veo** | Na in the lion head bounces up and down in the middle of the yard |
| C04 | 0:19–0:26 | Toàn: Na nhảy, Ga gõ trống phía sau | **Veo** | wide shot, Na dances in front, Ga drums behind her |
| C05 | 0:26–0:33 | Cận đầu lân lắc trái–phải | **Veo** | close-up, Na shakes the lion head left and right playfully |
| C06 | 0:33–0:40 | Na bỏ đầu lân, quay ra máy quay tự lắc đầu (mời trẻ) | **Veo** | Na lowers the lion head and shakes her own head at the camera, inviting viewers |
| C07 | 0:40–0:47 | Ga vừa gõ vừa lắc lư | **Veo** | Ga sways side to side while drumming |
| C08 | 0:47–0:54 | Cận mắt lân nháy → Na nháy mắt | **Veo** | close-up, the lion head's big eye blinks, then Na winks |
| C09 | 0:54–1:01 | Na quay lưng vẫy hai tay làm đuôi lân, ngoái lại cười | **Veo** | Na turns around wiggling both hands behind her like a tail, looks back and giggles |
| C10 | 1:01–1:08 | Na nhảy vòng tròn nhỏ quanh sân | **Veo** | Na dances in a small circle around the yard |
| C11 | 1:08–1:15 | Cận Ga gõ trống cười tít mắt | **Veo** | close-up Ga drumming, laughing with squinted eyes |
| C12 | 1:15–1:22 | Ánh sáng dịu, Na đội lân từ từ ngồi xổm | **Veo** | softer light, Na in the lion head slowly crouches down low |
| C13 | 1:22–1:29 | Na bật nhảy lên, Ga giơ dùi | **Veo** | Na jumps up high, Ga raises his drumsticks |
| C14 | 1:29–1:36 | Đèn lồng đỏ đung đưa (không nhân vật) | **dung** (0 credit) | 1 ảnh Nano Banana đèn lồng hiên 16:9 + FFmpeg lắc nhẹ/zoompan ≤ 4 s (hoặc Blender); tối đa 1 cảnh/MV |
| C15 | 1:36–1:43 | Ga đội thử đầu lân, Na giành gõ trống | **Veo** | Ga tries on the lion head clumsily while Na grabs the drumsticks and drums |
| C16 | 1:43–1:50 | Na + Ga cùng nhảy cười lớn | **Veo** | Na and Ga dance together laughing |
| C17 | 1:50–1:57 | Chắp tay "Chúc mừng năm mới!" | **Veo** | Na and Ga put palms together and bow to the camera |
| C18 | 1:57–2:05 | Na nháy mắt "Bye bye! Ga Nu Na!" + logo | **OUTRO chung** | clip OUTRO dùng chung |
Tổng Veo T2: **16 clip**.

## Không tốn credit (dung-mv-3d.yml)
- Karaoke tiếng Việt BẮT BUỘC (lời bản A chưa rõ), dựng theo phách, đèn lồng, logo, loudnorm: FFmpeg. 720p → 1080p: Real-ESRGAN.
- **Shorts 9:16 từ C01 + C06 + C13 (16:9) đặt giữa nền mờ** – 0 Veo thêm. Chủ đề "Bé lắc đầu như lân".
- Thumbnail: khung C01/C03 (Na đội lân há miệng) + "TÙNG TÙNG CHENG!".

## Thứ tự làm
M1 → khung C01–C04 → Veo C01, C02 → khung C05–C09 → Veo C03–C09 → khung C10–C17 → Veo C10–C13, C15–C17.

## OUTRO chung (cả 2 MV và kênh nhạc)
| OUTRO | ảnh + Veo | Na (đồ chuẩn váy trắng hoa tím) cận mặt trước nền sân nhà đơn giản, nháy mắt + vẫy tay "bye bye" | credit 10 = 5 T1 + 5 T2 |
