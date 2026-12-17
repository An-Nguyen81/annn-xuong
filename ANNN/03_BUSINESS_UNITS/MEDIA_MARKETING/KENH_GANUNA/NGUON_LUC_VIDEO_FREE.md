# GaNuNa — Gom mọi nguồn làm phim MIỄN PHÍ (không thẻ) — 10/12/2026

Nguyên tắc: mỗi ngày tiêu hết hạn mức free của từng nguồn, cảnh "đinh" (hook, cao trào, mặt cận) dùng nguồn xịn, cảnh nền/chuyển dùng nguồn đại trà. Ghép cuối ở CapCut (MCP capcut trên máy An) hoặc ffmpeg trên GitHub.

| Nguồn | Hạn mức free | Dùng cho | Cách chạy |
|---|---|---|---|
| Google Flow (Veo 3.1 + Nano Banana Pro) | 50 credit/ngày ≈ 5 clip Veo 3.1 Lite ~8s; Frames to Video, Characters, Scenebuilder | Hook 10s, cảnh cao trào, mặt cận Na/Ga | Claude in Chrome trên tài khoản Google của An |
| Dreamina (CapCut) – Seedance 2.0 | credit free hằng ngày (tuỳ vùng), có watermark | Cảnh hành động, chạy đua, rượt | Claude in Chrome, cắt watermark khi dựng khung 16:9/9:16 |
| Kling | ~66 credit/ngày ≈ 6 clip 5s (bản cũ) | Cảnh phụ, cảnh nền có nhân vật | Claude in Chrome |
| Kaggle GPU – Wan 2.2 TI2V-5B | 30 giờ/tuần | CHỈ task phụ: cảnh nền/toàn cảnh làng không mặt cận, nháp thử chuyển động, test prompt | GitHub Actions `phim-kaggle-ganuna.yml` (cần KAGGLE_USERNAME/KEY) |
| HF ZeroGPU – Wan 2.2 | vài phút/ngày | CHỈ task phụ (như Kaggle) | `thu-video-mo.yml` |
| CapCut desktop (MCP capcut) | free | Dựng timeline, phụ đề, nhạc, SFX, xuất 16:9 + 9:16 | MCP trên máy An |
| Nhạc/giọng | acemusic, edge-tts | Nhạc nền, lồng tiếng | đã có trong xưởng |

Năng lực ước tính/ngày: Flow 5 + Dreamina 2–3 + Kling 6 + Kaggle ~15 ≈ 28 clip ≈ 1 tập 6–7 phút mỗi 1,5–2 ngày.

Thứ tự cho tập 1 (35 shot): hook s04/s11/s12/s18/s26 → Flow; đua & rượt s19/s23/s25 → Dreamina; còn lại → Kling; Kaggle chỉ cho cảnh nền/chuyển không có mặt nhân vật.

Lưu ý:
- Flow ghi 18+ và có thể cho người duyệt xem nội dung tải lên → chỉ tải ảnh hoạt hình, không bao giờ ảnh thật của con.
- Nền tảng có thể chặn nhân vật trẻ em → shot bị chặn chuyển sang nguồn xịn khác (Kling → Dreamina → Flow), KHÔNG đẩy shot chính sang Kaggle/Wan.
- Không mua credit, không gắn thẻ.

## Quyết định 17/12/2026 (An duyệt)
Video Wan 2.2 trên Kaggle xấu hơn bản cũ → Kaggle/HF Wan CHỈ làm task phụ. Không dùng cho hook, cao trào, mặt cận Na/Ga; không gửi clip Kaggle/HF lên Telegram cho An như thành phẩm. Clip Kaggle lưu với tiền tố `phu_` trong release `ganuna-clip`.
