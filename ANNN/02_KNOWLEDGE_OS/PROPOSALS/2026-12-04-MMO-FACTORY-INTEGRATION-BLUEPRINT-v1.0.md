# ANNN MMO Factory – Integration Blueprint v1.0

- **Ngày:** 04/12/2026
- **Trạng thái:** ĐỀ XUẤT – chờ An duyệt (vùng `02_KNOWLEDGE_OS/PROPOSALS/`, cấp L1)
- **Người soạn:** Claude, dựa trên audit hệ thống thật trên máy An và repo `annn-daunao`
- **Nguyên tắc:** Additive Architecture – Preserve Existing System, Extend & Integrate. Chưa cài đặt gì theo Blueprint này.

---

## 0. Ba quyết định An đã chốt
1. Phân phối **đồng thời YouTube, Facebook, TikTok**. Mỗi nền tảng có bản tối ưu riêng, không đăng nguyên 1 file cho cả ba.
2. **Kids Music** = sáng tác độc quyền + tác phẩm dân gian/đã xác minh quyền. Hai nguồn này quản lý riêng.
3. **Short Film** = sản xuất bằng AI, mở đầu bằng chủ đề **Cảnh Giác Bắt Cóc**, hướng cảnh báo cộng đồng.

---

## 1. Bản đồ hệ thống ANNN hiện hữu (audit 04/12/2026)

### 1.1 Các vị trí vật lý
| Hệ | Vị trí thật | Ghi chú |
|---|---|---|
| **ANNN Command Center** | `D:\AI - Agent\n8n-Monica-Roadmap\ANNN` | Gốc chính. `D:\AnNN-DauNao\ANNN` là junction trỏ về đây, nên repo `annn-daunao` chứa luôn ANNN (chỉ file chữ). |
| **Video AI Director (VAD)** | `D:\AI-OS\video-ai-director` | Shared AI Media Engine, gồm: domain adapter → knowledge pack → story director → scene plan JSON → validator → **An duyệt storyboard** → provider router (voice/music/sfx/image) → Remotion → MP4. Đã có domain `annn`, `da-tra-tu-vi`, `tu-vi`; có Studio web 127.0.0.1:4317 và Knowledge OS riêng. GateGuard ghi: **chỉ đọc** với agent. |
| **Đầu Não** | `D:\AnNN-DauNao` + repo GitHub riêng `An-Nguyen81/annn-daunao` | Skill `dau-nao`, 3 Nguồn, `linh-vuc/`, lịch ☁️ cloud, bản sao sync trong `ANNN/00_CORE/DAU_NAO_SYNC/`. |
| **OpenClaw** | Workspace `ANNN/04_AI_ENGINE/OPENCLAW/{main,research}` | Gateway native trên Windows. Backup cấu hình 03/12 nằm ở `ANNN/99_BACKUP/openclaw-*-default-20261203`. |
| **Lemo-Opuscar** | `C:\Users\An Nguyen\lemo-opuscar` (repo công khai `lemomo-ai/lemo-opuscar`) + plugin Claude Code | Thư viện làm phim bằng code. XCG-T01 dựng bằng thư viện này. |

### 1.2 Cấu trúc ANNN (giữ nguyên)
`00_CORE` (DNA, GateGuard, Governance, Identity, Specs 00–15) · `01_COMMAND_CENTER` (Agent Registry, Task Queue, Workflows, Execution Logs) · `02_KNOWLEDGE_OS` (SOP, Prompts, Research, Database, Memory, **PROPOSALS**) · `03_BUSINESS_UNITS` (REAL_ESTATE, MEDIA_MARKETING, DA_TRA_TU_VI, BUSINESS_INTELLIGENCE, `05_BRANCH_FACTORY_SPEC.md`) · `04_AI_ENGINE` (OpenClaw, Claude, MCP, ACP, Agents) · `05_AUTOMATION` · `06_ASSETS` · `07_REPORTS` · `99_BACKUP`

### 1.3 GateGuard hiện hành (`00_CORE/APPROVAL_POLICY/GATEGUARD.md`)
| Cấp | Hiện hành |
|---|---|
| L0 | Đọc, tìm kiếm, tổng hợp: tự làm |
| L1 | Viết nháp, báo cáo, ghi vào PROPOSALS và 07_REPORTS: tự làm |
| L2 | Chạy script/test, tạo/sửa file trong ANNN (trừ 00_CORE): tự làm + ghi log |
| L3 | Đăng bài, gửi tin, gọi API ngoài có ghi dữ liệu: DỪNG, chờ "duyệt" |
| L4 | Thanh toán, xoá, sửa 00_CORE, sửa cấu hình OpenClaw/hệ thống, cài phần mềm, đổi quyền: DỪNG, chờ "duyệt L4" |

**Đối chiếu với đề xuất L0–L4 cho MMO:** khớp hoàn toàn. Riêng "Render, kiểm tra, lập lịch **nháp**" thuộc L2 (chạy script). → **Không cần sửa GateGuard.** MMO Factory dùng nguyên GateGuard hiện hành, không hạ cấp quyền nào.

---

## 2. Tài sản có sẵn – TÁI SỬ DỤNG, không tạo bản sao

| Nhóm | Tài sản có sẵn | Dùng cho MMO Factory |
|---|---|---|
| Agent | `main` (CEO, L2), `research` (L1) trong OpenClaw | main = điều phối MMO; research = Market/Story Research. **Không bật agent mới** (máy 7,8 GB RAM; `media` đang "chưa bật"). |
| Vai (SOP đóng vai) | 12 vai trong `KE_HOACH_2_KENH_MMO.md` (Trinh sát Trend, Nhạc lý, Nhạc sĩ, Biên kịch, Đạo diễn hình, Sản xuất, Phụ đề, QC, Phát hành, Phân tích, Thợ săn Mega-hit, Phòng Sáng tạo) | Ánh xạ sang 7 bộ phận Kids Music và 8 bộ phận Short Film (mục 3). Không viết lại vai. |
| Kế hoạch | `KE_HOACH_2_KENH_MMO.md` v1.1, `KE_HOACH_NOI_DUNG_XUYEN_SUOT.md`, `09_MULTI_BRANCH_CONTENT_SYSTEM.md`, `05_BRANCH_FACTORY_SPEC.md` | Là nền chiến lược. Blueprint chỉ bổ sung phần còn thiếu: Rights, Distribution, BI. |
| Tri thức | `SOP/SO_TAY_NHAC_LY_THIEU_NHI.md`, `KENH_NHAC_THIEU_NHI/NHAN_VAT.md` (Tini Town), `SCRIPTS/BAT_COC_TRE_EM/SERIES_BIBLE.md` + `TAP_01`, `HE_THONG_VIDEO_ANNN.md` (30 link đã học) | Character Bible / Story Bible ban đầu. |
| Sản xuất | **VAD** (pipeline scene plan → validator → render Remotion) · **Lemo-Opuscar** (hoạt hình bằng code, đã ra XCG-T01) · CapCut MCP · OpenMontage · OpenMotion | Xem xung đột X1 ở mục 8. |
| Phim mẫu | `PRODUCTION/XCG-T01` (bản FINAL ~96 MB + trailer dọc 60s + REVIEW 04/12) | Tập chuẩn để đo chất lượng. |
| Hạ tầng cloud | Repo `annn-daunao`, GitHub Actions (Phi Công, báo Telegram, workflow thử "Dung phim hoat hinh"), lịch ☁️, Telegram bot An-AI-Agent, `viec/cho-an-duyet.md` | Kênh báo cáo + cổng duyệt cho MMO. |
| Quản trị | GateGuard, `EXECUTION_LOGS/`, `99_BACKUP/`, git tag `core-freeze-2026-12-04` | Log, backup, rollback. |

---

## 3. Module MỚI cần bổ sung (additive)

Vị trí đề xuất theo quy ước repo hiện tại: **`ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/MMO_FACTORY/`**. Hai thư mục kênh đang có (`KENH_NHAC_THIEU_NHI`, `KENH_PHIM_NGAN`) **giữ nguyên tên và vị trí**, chỉ được tham chiếu từ Channel Registry, không di chuyển.

```
MEDIA_MARKETING/
├── KE_HOACH_2_KENH_MMO.md            (giữ nguyên)
├── KENH_NHAC_THIEU_NHI/              (giữ nguyên = Kênh 01, thêm thư mục con mới bên trong)
│   ├── ORIGINAL/                     [MỚI] sáng tác độc quyền + hồ sơ sở hữu, bản gốc
│   ├── TRADITIONAL_LICENSED/         [MỚI] dân gian/công cộng/cấp phép + hồ sơ xác minh quyền
│   └── CHARACTER_BIBLE/              [MỚI] dựa trên NHAN_VAT.md (NHAN_VAT.md giữ nguyên)
├── KENH_PHIM_NGAN/                   (giữ nguyên = Kênh 02)
│   └── BIBLES/                       [MỚI] Character / Story / Scene Bible + Asset Library index
└── MMO_FACTORY/                      [MỚI]
    ├── CORE/
    │   ├── CHANNEL_REGISTRY.md       kênh 01, 02 (sẵn chỗ cho kênh 03…10): chiến lược, nhân vật, nền tảng, trạng thái
    │   ├── CONTENT_DB.csv            mỗi nội dung 1 dòng: mã, kênh, nguồn (original/licensed), trạng thái, nền tảng
    │   ├── ASSET_REGISTRY.csv        nhân vật, nhạc, hình, giọng: nguồn, giấy phép, đường dẫn
    │   └── RIGHTS/                   hồ sơ quyền từng tác phẩm (lời, bản phối, bản ghi âm, hình) + nhãn AI-generated
    ├── DISTRIBUTION/
    │   ├── PLATFORM_RULES.md         YouTube (long + Shorts, Made for Kids), Facebook (Reels/Video/Page), TikTok
    │   ├── CONFIG_KENH01.md / CONFIG_KENH02.md   cấu hình phân phối riêng từng kênh
    │   └── LICH_DANG.csv             lịch + trạng thái từng nền tảng
    └── BI/
        ├── KPI_KENH01.csv / KPI_KENH02.csv       5 nhóm chỉ số, tách theo nền tảng
        ├── PNL_KENH01.csv / PNL_KENH02.csv       P&L riêng, không gộp
        └── REPORTS/                  báo cáo tuần/tháng của Growth Agent
```

**Mở kênh thứ 3–10:** thêm 1 dòng trong CHANNEL_REGISTRY + 1 thư mục kênh + 1 CONFIG + 1 cặp KPI/PNL. Không sửa CORE.

---

## 4. Phân vai: bộ phận mới ánh xạ vào vai cũ

### Kênh 01 – Kids Music (Tini Town)
| Bộ phận | Vai có sẵn | Thực thi |
|---|---|---|
| Market Research | Trinh sát Trend + Thợ săn Mega-hit | research / ☁️ |
| Music Director | Học giả Nhạc lý (+ Sổ tay nhạc lý) | main / ☁️ |
| Songwriter | Nhạc sĩ | main / ☁️ |
| Character Designer | (mới) dựa trên NHAN_VAT.md | main |
| Animation Director | Đạo diễn hình | main → VAD/Lemo |
| Video Producer | Sản xuất + Phụ đề + QC | An + VAD/Lemo |
| Distribution Agent | Phát hành + Phân tích | main soạn, **An đăng (L3)** |

### Kênh 02 – AI Short Film (Xóm Cảnh Giác)
| Bộ phận | Vai có sẵn | Thực thi |
|---|---|---|
| Story Research | Trinh sát Trend | research / ☁️ |
| Scriptwriter | Biên kịch | main / ☁️ |
| Storyboard Artist | Đạo diễn hình | main / ☁️ |
| Character Designer | (mới) Character Bible | main |
| AI Film Director | Lemo-Opuscar DIRECTOR.md / VAD Story Director | ☁️ / máy |
| Voice & Sound | TTS (edge-tts/Piper) + nhạc tổng hợp bằng code | ☁️ / máy |
| Film Editor | build/edl/trailer (XCG-T01) | ☁️ Actions / máy |
| Publishing Agent | Phát hành + Phân tích | main soạn, **An đăng (L3)** |

**Khung phim chuẩn Kênh 02:** Cold Open → Character Setup → Conflict → Climax (nhận biết nguy hiểm, tìm trợ giúp an toàn) → Resolution (gia đình + người có trách nhiệm cùng xử lý) → Safety Message. Không mô tả cách phạm tội, không khai thác nỗi sợ quá mức.

---

## 5. Sơ đồ kết nối OpenClaw – Claude – Video AI Director

```
                An (Telegram / Zalo / Claude Desktop)
                              │ lệnh · duyệt L3/L4
          ┌───────────────────┴───────────────────┐
   OpenClaw main (máy nhà)              Claude ☁️ (lịch cloud, không cần máy)
   điều phối · đọc GateGuard            research · viết · code phim · báo cáo
          │                                         │
          └──────── repo annn-daunao (bộ nhớ chung, ANNN qua junction) ────────┘
                              │  INTERFACE = file
   ┌─────────────────────────┼──────────────────────────┐
 scene-plan / storyboard   hoathinh/RENDER flag      viec/cho-an-duyet.md
   │ (L2, An duyệt)           │                          │
 VAD (máy nhà)            Actions "Dung phim"         Telegram An-AI-Agent
 voice·music·Remotion     (Lemo-Opuscar, cloud)       báo cáo · duyệt
   └──────────── MP4 + metadata → MMO_FACTORY/DISTRIBUTION (L3: An đăng) ────────────┘
```

- **Interface duy nhất là file trong repo.** Module MMO không gọi API nội bộ của VAD, không sửa prompt/agent cũ.
- VAD nhận việc qua **domain mới** (`domains/mmo-kids-music`, `domains/mmo-short-film`). Đây là thêm adapter, không sửa core VAD, nhưng vẫn là ghi vào VAD nên cần **An duyệt L4** (GateGuard đang để VAD ở chế độ chỉ đọc).

---

## 6. Dữ liệu: dùng chung và riêng từng kênh

| Dùng chung (MMO_FACTORY/CORE) | Riêng Kênh 01 | Riêng Kênh 02 |
|---|---|---|
| Channel Registry, Content DB (cột `kenh`), Asset Registry, Rights, Platform Rules, GateGuard, Execution Logs | Character Bible Tini Town, ORIGINAL/, TRADITIONAL_LICENSED/, CONFIG_KENH01, KPI/PNL_KENH01 | Story/Scene/Character Bible Xóm Cảnh Giác, Asset Library phim, CONFIG_KENH02, KPI/PNL_KENH02 |

**KPI 5 nhóm (tách theo nền tảng, không cộng cơ học):** Growth (view, follower, tốc độ) · Retention (thời lượng xem, % xem hết) · Engagement (bình luận, share) · Production (chi phí/video, giờ sản xuất) · Revenue (doanh thu, RPM, điều kiện kiếm tiền YPP / Facebook / TikTok).

---

## 7. Quy trình sản xuất và phân phối (Content Master)

1. **Ý tưởng** (Trend + Mega-hit + Sáng tạo) → An chọn
2. **Kịch bản / bài hát** (L1) → **Rights check** (Original: lưu bản gốc + ngày; Licensed: hồ sơ quyền đủ 4 lớp lời/phối/thu âm/hình)
3. **Storyboard / scene plan** (L1) → **An duyệt storyboard** (giữ đúng quy tắc của VAD)
4. **Render** (L2) qua VAD hoặc Lemo → **QC** (checklist trong kế hoạch + 8 bước brief→ship)
5. **Content Master**: MP4 gốc + metadata + quyền + tài sản → CONTENT_DB
6. **Platform Adaptation**: 16:9 long / 9:16 Shorts-Reels-TikTok; tiêu đề, caption, hashtag riêng; nhãn Made for Kids (Kênh 01); khai báo nội dung AI theo quy định từng nền tảng
7. **Lịch đăng nháp** (L2) → **An duyệt đăng (L3)** → ghi `LICH_DANG.csv`
8. **Đo lường** → KPI/PNL từng kênh → Growth Agent trả lời 6 câu hỏi (chủ đề tăng, nhân vật được yêu thích, nên làm series, chi phí/hiệu quả, nên dừng, đủ điều kiện kiếm tiền chưa)

---

## 8. XUNG ĐỘT phát hiện khi audit: DỪNG và báo An (không tự xử lý)

| # | Xung đột | Phương án | Cần An |
|---|---|---|---|
| X1 | **Hai bộ dựng video có sẵn:** VAD (Remotion, shared engine) và Lemo-Opuscar (đã dựng XCG-T01). Quy tắc: "không tạo bộ dựng thứ hai trùng chức năng". | **A.** VAD là pipeline chính (plan → validator → duyệt → render); Lemo-Opuscar là *provider hoạt hình* gọi qua VAD. **B.** Giữ phân vai: Lemo cho hoạt hình nhân vật chuyển động (Kênh 02, có thể cả Kênh 01); VAD cho video dữ liệu/kiến thức và Kênh 01 dạng karaoke. | Chọn A hoặc B |
| X2 | Hôm nay tao đã tạo **3 lịch ☁️ MMO** (Trend/Sáng tạo 06:13, Âm nhạc 09:07, Film 21:17) và workflow **"Dung phim hoat hinh"** trước khi có Policy. Có thể trùng với lịch "Gọn" của OpenClaw. | Đã **TẠM TẮT** 3 lịch MMO (chưa xoá). Workflow "Dung phim" chỉ chạy khi bấm tay; đang có 1 lần dựng thử XCG-T01 để kiểm thử. Sau khi duyệt: hoặc ☁️ thay "Gọn" (OpenClaw tắt cron MMO), hoặc OpenClaw giữ, ☁️ bỏ. | Chọn ai chạy lịch MMO |
| X3 | GateGuard để VAD **chỉ đọc**. Tích hợp qua domain mới cần ghi vào VAD. | Chỉ thêm `domains/mmo-*` + skill, không đụng `packages/core`; backup trước. | "duyệt L4" khi tới Giai đoạn 02 |
| X4 | AGENTS.md của main: "Không tạo cron gọi model khi chưa được An duyệt". Lịch ☁️ của Đầu Não là ngoài OpenClaw, đã được An duyệt 04/12. | Ghi rõ vào Channel Registry: lịch MMO thuộc hệ nào. | Xác nhận |
| X5 | Repo cloud ghi được vào ANNN (qua junction + đồng bộ 30 phút). Tác vụ cloud phải theo GateGuard: không ghi 00_CORE, log L2 vào EXECUTION_LOGS. | Thêm luật này vào prompt mọi lịch ☁️ có đụng ANNN. | Không |

---

## 9. Kiểm thử, rollback và lộ trình triển khai

| Giai đoạn | Việc | Hoàn thành khi | Kiểm thử | Rollback |
|---|---|---|---|---|
| **01 Audit** | Bản đồ + danh sách tài sản (tài liệu này) | An duyệt Blueprint | Đối chiếu từng mục với máy | Không cần |
| **02 MMO Core** | Tạo `MMO_FACTORY/` + thư mục con mới trong 2 kênh; điền Registry, DB, Asset, Rights từ tài sản có sẵn | Có cấu trúc, mọi file cũ còn nguyên (so `git diff` với tag `core-freeze-2026-12-04`: chỉ có file **thêm**) | Script đếm: 0 file cũ bị sửa/xoá | `git revert` commit giai đoạn 02 |
| **03 Kids Music** | Chạy thử 1 bài: ý tưởng → lời → rights → storyboard → render (VAD/Lemo theo X1) → QC → bản 3 nền tảng (chưa đăng) | Có 1 Content Master đạt QC ≥ 8/10 | QC checklist + An nghe/xem | Xoá nhánh thử, giữ log |
| **04 Short Film** | Hoàn thiện XCG-T01 (đã có bản FINAL) theo khung 6 nhịp + Bibles; quy trình hoá cho T02 | 1 phim đạt QC, có đủ Bibles | QC + An xem | Như trên |
| **05 Multi-platform** | Kết nối YouTube/Facebook/TikTok (OAuth do An tự cấp), lịch đăng nháp, đo KPI | Mỗi nền tảng đăng thử 1 video sau khi An duyệt | Kiểm tra trạng thái từng nền tảng | Gỡ kết nối, xoá lịch nháp |

**Mọi giai đoạn:** báo cáo trước/sau trong `07_REPORTS/`, log vào `EXECUTION_LOGS/`, mỗi thay đổi 1 commit có tag phiên bản (`mmo-factory-gd02`…), làm từng giai đoạn một.

---

## 10. ANNN SYSTEM PRESERVATION POLICY (đề xuất đưa vào 00_CORE: cần "duyệt L4")
Không xoá Prompt cũ · Không ghi đè Agent cũ · Không thay nhiệm vụ đang chạy · Không nhân bản module đã có · Không đổi cấu trúc dữ liệu cũ khi chưa có phương án tương thích · Không tự đổi Gateway/kết nối OpenClaw · Không tự đổi GateGuard · Mọi tính năng mới có phiên bản, log, rollback · Báo cáo trước và sau · **Gặp xung đột thì dừng tại điểm đó và báo cáo**, không xoá tài sản cũ.
*(Hiện đã có bản tạm ở `D:\AnNN-DauNao\_he-thong\QUY_TAC_LOI.md`, ngoài 00_CORE, mọi lịch ☁️ đều đọc.)*

---

## 11. Thay đổi Claude đã làm hôm nay (báo cáo trước/sau)
| Thay đổi | Trạng thái | Rollback |
|---|---|---|
| Repo riêng `annn-daunao` + .gitignore (không đẩy bí mật, media) | Đang chạy | Xoá repo |
| Actions: Phi Công (WP REST), Báo Telegram, Dung phim (chỉ chạy tay) | Đang chạy | Xoá file workflow |
| 8 lịch ☁️ (bản tin, đối thủ, Phi Công, index, MMO chủ đề, trinh sát, radar, tự đánh giá) + "annn.vn Tăng trưởng" | Bật | Tắt từng lịch |
| 3 lịch ☁️ MMO (06:13, 09:07, 21:17) | **Tạm tắt** chờ Blueprint | – |
| 8 lịch cũ cần máy | Tắt, **không xoá** | Bật lại |
| Task Windows `\AnNN\DauNao-DongBo-GitHub` (30 phút) | Bật | `Disable-ScheduledTask` |
| `_he-thong/QUY_TAC_LOI.md`, tag `core-freeze-2026-12-04` | Có | – |
| **Không đụng:** 00_CORE, GateGuard, Agent/AGENTS.md OpenClaw, cấu hình Gateway, VAD | ✔ | – |

---

## 12. An cần quyết định để mở Giai đoạn 02
1. **Duyệt Blueprint v1.0** (hoặc ghi chỗ cần sửa).
2. **X1:** bộ dựng theo phương án **A** hay **B**.
3. **X2:** lịch MMO chạy bằng **☁️ Claude cloud** (không cần máy) hay **OpenClaw "Gọn"** (cần máy bật).
4. **"Duyệt L4"** đưa Preservation Policy vào `00_CORE` (khi tới giai đoạn 02).
