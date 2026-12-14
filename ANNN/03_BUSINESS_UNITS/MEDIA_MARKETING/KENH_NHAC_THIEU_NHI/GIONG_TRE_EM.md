# Giọng trẻ em cho nhạc ACE-Step – nghiên cứu và cách làm (14/12/2026)

**Vấn đề:** An nghe giọng hát ACE-Step 1.5 như NGƯỜI LỚN; cần giọng bé 4–7 tuổi, sáng, rõ chữ tiếng Việt.
**Ràng buộc:** chỉ công cụ miễn phí + được dùng thương mại; không tiêu tiền; không lấy giọng thật của trẻ em nào (kể cả con An) làm mẫu; không clone giọng ca sĩ/nhân vật có bản quyền.

## 1. Phát hiện chính (đo thật trên TT-20261214_VI_1.mp3)

Đo cao độ (F0, librosa pyin) trên giọng hát đã tách bằng demucs:

| | F0 trung vị | F0 trung bình | p10 – p90 |
|---|---|---|---|
| Bản gốc ACE-Step | **293 Hz** | 333 Hz | 194 – 468 Hz |

→ Cao độ **đã nằm trong vùng giọng trẻ (250–400 Hz)**. Giọng "nghe như người lớn" **không phải do cao độ** mà do **âm sắc**: formant (cộng hưởng thanh quản) thấp như phụ nữ trưởng thành, cách hát kiểu ca sĩ pop (vibrato, hơi thở). Vì thế `giong_tre.py` cũ (nâng cao độ + formant bằng rubberband 2 lượt) vừa méo vừa đánh sai chỗ.
Trẻ em 5–7 tuổi có thanh quản ngắn hơn phụ nữ ~15–20% → formant cao hơn ~1.15–1.25 lần. Đó là thứ cần đổi.

## 2. Các hướng đã xét

| Hướng | Chất lượng giọng trẻ | Giấy phép / chi phí | Rủi ro pháp lý | Kết luận |
|---|---|---|---|---|
| **A. Thẻ prompt ACE-Step** ("child vocal", "kids choir", "young girl voice") | Thấp–vừa: model không có điều khiển giọng trẻ riêng; prompt hiện đã có "bright child vocal, kids choir on chorus" mà vẫn ra giọng người lớn | ACE-Step 1.5: MIT, miễn phí | Thấp | Giữ, nhưng không đủ |
| A2. ACE-Step reference audio / cover / LoRA | Có thể tốt | MIT; LoRA cần ~8 bài mẫu + GPU | **Cần giọng trẻ mẫu** → không có nguồn hợp pháp (xem B) | Không làm |
| **B. Chuyển giọng (Seed-VC hát, RVC, so-vits-svc, OpenVoice)** | Cao nhất nếu có giọng đích | Seed-VC code GPL-3, RVC MIT, so-vits-svc AGPL/BSD tùy bản; miễn phí | **Cao**: cần giọng mẫu ĐÍCH là một đứa trẻ thật. Không tìm được bộ giọng trẻ em hát nào cho thương mại: "Children's Song Dataset" thực ra do **ca sĩ người lớn** hát và là **CC BY-NC-SA (cấm thương mại)**; CMU Kids/ PF-STAR/ MyST: LDC trả phí hoặc phi thương mại; bộ HF "Children-Voice" có điều khoản riêng. Dùng giọng trẻ thật (kể cả con An) = vi phạm ràng buộc + rủi ro quyền nhân thân/ dữ liệu trẻ em. Giọng "trẻ tổng hợp" từ TTS khác cũng có nguồn gốc dữ liệu không rõ | **Loại** |
| **C. Tổng hợp hát (OpenUtau/DiffSinger voicebank trẻ em)** | Vừa; phải nhập nốt nhạc tay, không ăn khớp nhạc ACE-Step | OpenUtau MIT; mỗi voicebank có điều khoản riêng, đa số cấm/giới hạn thương mại; rất ít voicebank tiếng Việt (vd JANI), chưa thấy voicebank **trẻ em tiếng Việt** cho thương mại | Vừa (phải đọc ToU từng voicebank; nhiều bản là giọng người lồng tiếng "nhân vật") | Không khả thi tự động |
| **D. Tách vocal + đổi formant 1 lượt chất lượng cao (CHỌN)** | Vừa–khá: giọng mỏng, sáng, "nhỏ" hơn; giữ giai điệu, giữ chữ. Không đổi được phong cách hát | demucs MIT, Praat/parselmouth GPL-3 (chỉ là công cụ xử lý; âm thanh ra là của kênh), WORLD/pyworld BSD/MIT, librosa ISC; chạy CPU GitHub Actions miễn phí | **Thấp nhất**: không dùng giọng ai làm mẫu, chỉ biến đổi giọng AI của chính mình | **Làm** |
| D2. Hợp xướng trẻ (chồng nhiều bản lệch formant/timing) | Có thể dày hơn | Như D | Thấp | Việc sau |

## 3. Hướng đã chọn: `_tools/giong_tre_v2.py`

1. demucs `htdemucs` tách giọng / nhạc nền.
2. Đo F0 giọng TRƯỚC.
3. Đổi giọng **1 lượt** bằng Praat "Change gender" (PSOLA): nâng formant ×**1.18** (mặc định), **giữ nguyên cao độ** khi F0 trung vị ≥ 250 Hz (tự nâng tối đa 3 cung nếu giọng thấp; khi nâng thì nhạc nền cũng nâng cùng số cung để đúng tông). Có lựa chọn `--cach world` (vocoder WORLD).
4. Đo lại F0 + **hệ số co giãn formant thực tế** (so phổ bao trung bình trước/sau; đo F1/F2 từng khung bằng Praat không tin được với giọng hát ~300 Hz).
5. Trộn lại, chuẩn -14 LUFS → `<tên>_tre.mp3` + `<tên>_tre.json`. **Không ghi đè bản gốc.**

### Số đo chạy thật (GitHub Actions run 49325449957, 14/12/2026)

| Biến thể | F0 trung vị trước → sau | F0 TB sau | Formant đo được | Whisper sai chữ (bản trộn) |
|---|---|---|---|---|
| Bản gốc | 293 Hz | 333 Hz | ×1.00 | 71% |
| **praat ×1.18 (đã lưu: `_tre.mp3`)** | 293 → **293 Hz** | 318 Hz | **×1.17** | 75% |
| praat ×1.25 | 293 → 293 Hz | 320 Hz | ×1.22 | 68% |
| world ×1.18 | 293 → 293 Hz | 320 Hz | ×1.18 | 78% |
| praat ×1.18 + 2 cung | 293 → **333 Hz** | 378 Hz | ×1.155 | 76% |

- Ghi chú Whisper: Whisper small chấm giọng hát tiếng Việt dao động mạnh (cùng bản gốc lần 1 ra 128%, lần 2 ra 71%), nên chênh ±10% ở đây là nhiễu → **không thấy mất rõ chữ đáng kể**. Lần 1 (run 49321990140) cũng cho kết quả tương tự.
- File thử: `ORIGINAL/TT-20261214/audio/TT-20261214_VI_1_tre.mp3` (+ `.json`). 3 biến thể còn lại ở artifact `giong-tre-49325449957` (30 ngày) để An nghe A/B.

## 4. Cách bật

- **Thử 1 file có sẵn:** Actions → "Giong tre em" → `file` = đường dẫn mp3; `bien_the` mặc định `praat:1.18 world:1.18 praat:1.25` (cú pháp `cach:formant[:cung]`, biến thể đầu được lưu thành `_tre.mp3`); `luu=1` commit; `telegram=1` gửi An nghe.
- **Tự động trong tạo nhạc:** đặt biến repo `GIONG_TRE=1` (mặc định 0 = tắt). `tao-nhac.yml` sẽ thêm `<tên>_N_tre.mp3` cạnh mỗi bản được chọn (bản gốc giữ nguyên) và lưu `giong_tre_*.json`. Đổi mức formant bằng biến `GIONG_TRE_FORMANT` (vd 1.25).
- `giong_tre.py` cũ giữ nguyên, không dùng nữa.

## 5. Giới hạn & việc còn lại

1. **An nghe A/B** gốc / ×1.18 / ×1.25 / world / +2 cung → chọn mức, rồi mới bật `GIONG_TRE=1`. Đổi formant không đổi được **cách hát** kiểu người lớn (vibrato, luyến) – nếu An vẫn thấy "người lớn", chỉ còn cách đổi ở khâu tạo nhạc.
2. Thử prompt ACE-Step thêm (tốn ~16 phút CPU/bản, miễn phí): bỏ "bright cheerful child vocal" thay "children's choir, kids singing in unison, no vibrato, simple straight tone" để giảm kiểu hát ca sĩ.
3. Hợp xướng trẻ (D2): chồng 2–3 bản formant khác nhau (1.15/1.22) lệch 15–25 ms → nghe như nhóm bé hát.
4. Theo dõi: nếu xuất hiện bộ giọng trẻ em hát **có giấy phép thương mại + đồng ý của phụ huynh** (CC0/CC-BY) thì mới xét lại hướng B (Seed-VC/RVC).
5. Công bố AI: khi đăng, cân nhắc đánh dấu "nội dung chỉnh sửa/tổng hợp" (altered or synthetic content) của YouTube vì giọng hát là AI; bổ sung vào LUAT_KIEM_TIEN.md nếu An đồng ý.

Nguồn: ACE-Step 1.5 README (MIT; reference audio, LoRA); Seed-VC PyPI (GPL-3, mẫu đích 1–30 s); Zenodo "CSD: Children's Song Dataset" (CC BY-NC-SA 4.0, ca sĩ người lớn); Praat manual "Sound: Change gender".
