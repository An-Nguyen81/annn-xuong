# CHECKPOINT GIÁM ĐỐC MMO (tiết kiệm quota Claude – An 18/12/2026 14:14)
Đọc file này ĐẦU lượt; chỉ mở file đổi từ "commit_cuoi" (git diff --name-only <commit_cuoi>..HEAD). Cuối lượt ghi đè.
Lưu ý: repo clone ở /home/claude/annn-xuong (HEAD có thể detached → git fetch + checkout -B main origin/main); KHÔNG git add thư mục annn-xuong lồng bên trong. clip-mv là NHÁNH git, mv-khung/mv-wan/mv-dung/duyet-* là release (gh api REST). Thư mục KENH_NHAC_THIEU_NHI không nằm trong repo này. Bỏ qua thay đổi ORIGINAL/THU-* (máy thử nhạc tự chạy).

commit_cuoi: 0be00a8
cap_nhat: 2027-01-02 19:45 VN

## Trạng thái
- T1: XONG – An tự đăng YouTube 31/12 (phim 1Z6dj1H7ni4, nhảy v06 2EVp2u4gHO0, Short GN-M01). Không dựng lại.
- T2: XONG 17/17, MV 120 s + Short 9/10, chờ An duyệt (gửi 27/12 22:12).
- Sổ credit: T1 95, T2 115, GNN 60. Cộng dồn tới 30/12 = 650 → còn T1 197,5, T2 177,5, GNN 5. Lệch 18 (27–28/12) không gán. Đối soát 28/12 khớp (50→10 tính).
- An chưa nhắn lệnh nào từ 28/12 12:16 (29/12 chỉ gửi 2 link học, đã tự phân tích). Xưởng PC không đọc được Telegram Web (treo) → đã bỏ; duyet.py nay ghi nguyên văn "dừng/chê/làm lại/sửa T1|T2|GNN|MV|phim" vào tg_inbox.
- Phim ngắn "Dàn dép trên cây ổi" (phim-ngan/day-dep, 30 khung, An tự làm 29/12, Kaggle Wan) – khung đẹp, 3D đồng nhất; A03 có ông cầm remote lạc cảnh (chỉ ghi chú). Không phải việc của GĐ, không đổi.
- Actions xanh; thu-giong-nhac 1 nhánh/lần runner tắt (biết rồi, không sửa). Fanpage khoá. XCG không dựng. BĐS NGOÀI PHẠM VI.
- Báo cáo Tết 29/12 đã ghi + báo An 19:45 (nhắc duyệt T2, chọn nhạc V3 T1).

- 30/12 11:50: KHÔNG ĐỔI (không tin An, Actions xanh). An tự thêm clip-modal.yml + phim-ngan/modal (bấm tay, trần 30 phút) và phim ngắn con-gi-vay-ta, tron-ngu-trua – việc của An, GĐ không đụng.

- 30/12 19:45: KHÔNG ĐỔI. tg_inbox 1 tin riêng 15:51 (không phải lệnh). Actions xanh. Báo cáo Tết 30/12 ghi + báo An. An tự làm phim-ngan/mv-con-gi-vay-ta (35 khung) – không đụng.

- 31/12 11:45: KHÔNG ĐỔI. An tự làm Fanpage GaNa Music (GN-M01/M02, dang-fanpage.yml, duyệt Telegram) – lỗi bấm lặp An đã sửa 7ed060d; việc của An, GĐ không đụng. Credit cộng dồn 700 → T1 220, T2 200, GNN 10. Lệnh xưởng gia hạn tới 21:41.

- 31/12 19:45: An tự đăng loạt video (kho-phim.json: T01,M01,M02,T03,M03; dang-youtube-gana.yml duyệt Telegram) – việc của An. Báo cáo Tết 31/12 ghi + báo An.

- 01/01 11:45: KHÔNG ĐỔI (không lệnh An; An tự làm MV ngắn Xúc Xắc/Cao Bằng Bà, GN-T04/M04/M05/M06 – việc của An). Tối ưu: thong_ke_kenh.py đọc thêm GaNa Toons/Music (bao-cao/kenh trước chỉ có Ga Nu Na 0/0). Đã chạy thử xanh: GaNa Toons 3 video 6 view; GaNa Music 5 video 67 view, 1 sub – Short "Một! Hai! Ba! Chúc Tết" 173 view (mạnh nhất). Xóm Mình TV chưa có khoá (bỏ qua). Credit 750 → T1 242,5, T2 222,5, GNN 15.

- 01/01 19:45: KHÔNG ĐỔI. tg_inbox: 1 link TikTok @ducanimate 14:07 (máy tự học) + tin riêng. An tự làm GN-M07 Xúc Xắc remix, MV Cao Bằng Bà – việc của An. Báo cáo Tết 01/01 ghi + báo An. GaNa Music 169 view.

- 02/01 11:45: KHÔNG ĐỔI (không tin An; An tự làm GN-M08/M09/T06/T07 lên YouTube+Fanpage, MV Một Cái Thôi 31 cảnh – việc của An). Actions: GN-M08 lỗi 01/01 16:29 đã tự sửa a82a718. Credit 800 → T1 265, T2 245, GNN 20.

- 02/01 19:45: KHÔNG ĐỔI (không lệnh An; An tự làm GN-M10..M13 + luồng bình luận GaNa – việc của An). Báo cáo Tết 02/01 ghi + báo An. GaNa Music 343 view/2 sub.

## Việc lượt kế (03/01 11:41)
- Đọc tg_inbox.jsonl: An duyệt → Shorts/thumbnail; chê → lệnh làm lại. Lượt 19:41: báo cáo Tết (chỉ còn T2) + báo An. Lượt 11:41 03/01: credit cộng dồn 850 → T1 287,5, T2 267,5, GNN 25; nếu không đổi → chỉ checkpoint 1 dòng.
- Không có gì mới + không lỗi → checkpoint 1 dòng, dừng.
- Chờ An (viec/cho-an-duyet.md): nhạc V3 · dấu Veo/✦ · TT-20261215 giọng · GNN-002 · 3 concept hài · AGNES_API_KEY · Flashloop · XCG.
