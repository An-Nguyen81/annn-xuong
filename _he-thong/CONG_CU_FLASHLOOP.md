# FLASHLOOP – công cụ bổ sung của MMO Factory (V1.1, 19/12/2026)

Flashloop là **một công cụ trong hộp đồ**, không phải hệ mới. Giám đốc MMO vẫn ra lệnh, `lenh-xuong.md` và `TET_2027.md` vẫn là luật cao nhất: trái với hai file đó thì bỏ kết quả của bộ chọn.

| File | Việc |
|---|---|
| `_he-thong/cong-cu.json` | Sổ đăng ký công cụ: cũ + Flashloop, giá, giới hạn, ảnh gốc Na/Ga |
| `scripts/chon_cong_cu.py` | Chọn công cụ, ước giá, gác cổng duyệt, ghi sổ. Không tự gọi API |
| `_he-thong/so-cong-cu.csv` | Sổ chi phí công cụ ngoài Flow. 10 cột đầu trùng `flow-credit.csv` |
| `scripts/kiem_cong_cu.py` | Test tự động |

## Cách dùng (agent có Flashloop MCP)
1. `flashloop_get_credits` lấy số dư (không ghi số dư vào repo công khai này).
2. `python3 scripts/chon_cong_cu.py chon --loai video --hang-muc <mã> --canh <cảnh> --giay 8 --nhan-vat Na,Ga --flow-con <n> --fl-con <n> --duyet FL-xxxx`
3. Ra công cụ cũ → làm như trước giờ. Ra `flashloop-*` → `flashloop_estimate_cost`, rồi gọi đúng `lenh_mcp.tool` + `model`.
4. Ảnh Na/Ga: tải ảnh gốc bằng `flashloop_upload_media` rồi truyền URL làm tham chiếu. Chưa tạo nhân vật lưu sẵn trên Flashloop (`flashloop_reference_id` trống).
5. Lưu sản phẩm vào thư mục hạng mục đang có, tên mới `_v1`, `_v2`. Không ghi đè.
6. Ghi sổ ngay: `python3 scripts/chon_cong_cu.py ghi --cong-cu flashloop-... --hang-muc ... --canh ... --credit <credits_used thật> --clip <đường dẫn> --qc <điểm> --giay-tao <giây> --duyet FL-xxxx`
7. `python3 scripts/chon_cong_cu.py bao-cao` so QC, tỉ lệ đạt, credit, tốc độ từ số thật của cả hai sổ.

## Luật chọn
- Có sản phẩm đã duyệt → dùng lại.
- Mặc định: công cụ cũ đạt yêu cầu → dùng công cụ cũ. FFmpeg giữ phần dựng.
- `--uu-tien chat-luong`: Flashloop chỉ vượt lên khi **QC đo được** cao hơn, không dựa vào quảng cáo.
- T1, T2, OUTRO, GNN001: khoá Flashloop. Chỉ mở khi phiếu ghi đích danh cảnh (`canh=*` không có tác dụng).

## Cổng duyệt (GateGuard giữ nguyên)
Lệnh Flashloop tốn credit là gọi API ngoài (L3) → cần phiếu An tích [x] trong `viec/cho-an-duyet.md`:
`- [x] <ngày> | Flashloop | FL-0001 | hang_muc=TEST | canh=* | toi_da=1000 | <mô tả>`
Agent không được tự tích. Mua credit, nâng gói: chỉ An làm (L4).

## Giá lấy từ MCP ngày 19/12/2026 (credit Flashloop, KHÁC credit Flow)
| Việc | Credit |
|---|---|
| Veo 3, 4 / 6 / 8 giây | 1.000 / 1.500 / 2.000 |
| Seedance 2.0 Mini, 480p / 720p | 800 / 1.750 mỗi giây |
| Ảnh Muse Image 2 / Seedream 5.5 / Nano Banana 2 (1K) | 200 / 250 (+100 mỗi ảnh tham chiếu) / 400 |
| Nhạc Music v6 (2 bản) | 1.050 |
| Ghép video | 0 |
| Topaz nâng nét | Không báo trước được, chỉ biết sau khi chạy |

## Chưa xác minh
- Quyền thương mại, giới hạn gói, fair-use, luật chạy tự động: chưa đọc được điều khoản Flashloop. `quyen_thuong_mai = chua-xac-minh` nên bộ chọn chỉ cho mục đích `thu`. Đọc xong điều khoản mới đổi thành `da-xac-minh`.
- Chất lượng, tốc độ, độ giữ mặt Na/Ga: chưa có số đo.

## CHỜ AN DUYỆT – nối vào tác vụ hẹn giờ (chưa sửa gì)
Các tác vụ Giám đốc MMO, Xưởng phim PC, Xưởng phim máy ảo hiện không có kết nối Flashloop; lệnh của xưởng ghi "CHỈ DÙNG GOOGLE FLOW". Muốn chúng tự gọi được, sau khi 2 MV Tết xong:
1. Thêm kết nối Flashloop vào tác vụ "GaNuNa – Xưởng phim" (chỉ tác vụ này).
2. Thêm 1 dòng vào lệnh của nó: "Việc ghi `loai=flashloop` trong lenh-xuong.md kèm mã FL-xxxx đã tích [x]: làm theo _he-thong/CONG_CU_FLASHLOOP.md. Không có mã thì bỏ qua."
3. Giám đốc MMO: thêm "được ghi việc `loai=flashloop` khi có phiếu FL-xxxx đã tích".

## Gỡ bỏ
`git revert <commit tích hợp>`. Không file sản xuất, workflow hay tác vụ nào phụ thuộc phần này.
