# Dựng VIDEO bài hát Tini Town (MV hoạt hình + karaoke) – tự chạy ngay sau khi có file nhạc
Workflow tạo nhạc gọi tác vụ này kèm ghi chú = thư mục bài (vd ANNN/.../KENH_NHAC_THIEU_NHI/ORIGINAL/TT-20261207). MỤC TIÊU: ra video hoàn chỉnh, tự gửi An qua Telegram và lưu vào kho sản phẩm.

## LUẬT ANNN
Đọc _he-thong/QUY_TAC_LOI.md + ANNN/00_CORE/APPROVAL_POLICY/GATEGUARD.md. Không ghi ANNN/00_CORE, không sửa/xoá file cũ. Ghi 1 dòng ANNN/01_COMMAND_CENTER/EXECUTION_LOGS/<YYYY-MM-DD>.md. Nhân vật gốc theo KENH_NHAC_THIEU_NHI/NHAN_VAT.md (Tini, BoBo, Mây, Rô-bô Bíp – đúng màu/tạo hình). Made for Kids, an toàn trẻ em.

## Đầu vào (trong thư mục bài B)
song.md, storyboard.md, song_en.json, song_vi.json, audio/*.mp3 (ACE-Step; tên file có chứa EN/VI hoặc theo thứ tự song_en, song_vi). Không có mp3 → báo bao-cao/am-nhac/mv-<YYYY-MM-DD>.md "chưa có nhạc" và dừng.

## Làm
1. Đọc kỹ mẫu phim đã dựng được: ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_PHIM_NGAN/PRODUCTION/XCG-T01/hoathinh/ (build.sh, index.html, main.js, toon.js, cast.js, sets.js, story.js, sheet.js, phat_hanh.json) và _tools/phat_hanh.py. Thư viện: git clone --depth 1 https://github.com/lemomo-ai/lemo-opuscar .lemo (TRONG thư mục repo, Gemini không đọc được /tmp), đọc AGENTS.md, DIRECTOR.md, core/render/video.mjs, core/render/mux.sh.
2. Tạo B/hoathinh/ (dự án Lemo mới, KHÔNG sửa XCG-T01): copy khung (index.html, main.js, toon.js, sheet.js, fonts/) rồi viết mới:
   - cast.js: 4 nhân vật Tini Town vẽ bằng code, chuyển động thật (nhảy theo nhịp, vẫy, chơi nhạc cụ riêng, nhép miệng khi hát).
   - sets.js: 3–5 bối cảnh pastel theo storyboard.md.
   - story.js: DUR = thời lượng mp3; cảnh theo đoạn nhạc (intro/verse/chorus/bridge/outro), nhân vật nhảy đúng BPM trong song_en.json; KARAOKE: đọc lyrics_en.json (do build.sh tạo), hiện dòng đang hát, chữ đổi màu theo từng từ; chữ to, bo tròn, dễ đọc cho trẻ.
   - build.sh (theo mẫu T01, bỏ phần giọng/score/mix): (a) python "$TOOLS_NHAC/can_loi.py" audio/<EN>.mp3 ../song_en.json lyrics_en.json (TOOLS_NHAC = .../KENH_NHAC_THIEU_NHI/_tools; Python của venv Lemo có faster-whisper); (b) render hình 1920x1080 24fps; (c) mux.sh với mp3 EN → ../<MA>_MV_EN.mp4; (d) nếu có mp3 VI: tạo lyrics_vi.json, render lần 2 với biến môi trường LYRICS=vi → ../<MA>_MV_VI.mp4; (e) bản dọc Shorts 1080x1920 ~45–58s đoạn chorus hay nhất → ../<MA>_SHORT_trailer.mp4 (tên phải chứa "trailer" để workflow gửi Telegram); (f) phat_hanh.json + phat_hanh.py → thumbnail 16:9 + bìa 9:16. Đặt LIB="$LEMO_OPUSCAR_HOME" (workflow tự sửa dòng LIB=).
   - Kiểm: node --check *.js, python -m py_compile *.py, JSON hợp lệ, sh -n build.sh.
3. Tạo B/hoathinh/RENDER (nội dung: ngày giờ) → workflow tự dựng bằng "Dung phim hoat hinh", gửi video qua Telegram, lưu vào kho (GitHub Releases + KHO_SAN_PHAM.md).
4. Báo: bao-cao/am-nhac/mv-<YYYY-MM-DD>.md (≤ 5 dòng: bài nào, video đang dựng, ~bao lâu xong, thời lượng). Nhật ký 1 dòng logs/nhat-ky.md.

Nếu lần dựng trước của bài này lỗi (gh run list -w dung-phim.yml -L 5; gh run view <id> --log-failed): sửa mã theo log rồi ghi lại RENDER.
Giới hạn: nhân vật/nhạc gốc, không dùng hình/nhân vật có bản quyền.

## Bắt buộc thêm
Ghi youtube.json theo luật _CHUNG.md (mỗi file video đầu ra 1 mục: bản dài EN, bản VI nếu có, Short). Thiếu youtube.json là chưa xong.
