#!/usr/bin/env bash
# DÂY CHUYỀN SẢN XUẤT LIÊN TỤC – chạy 1 giờ/lần (Actions "Day chuyen san xuat").
# Không theo giờ cố định: xem trạng thái thật trong repo + các lượt Actions đang chạy, việc nào tới lượt thì đẩy đi.
# Làn nhạc (An duyệt 14/12/2026, NGHIEN_CUU_KENH_LON_2026-12.md mục 9): tối đa BAI_MOI_TUAN (mặc định 2) bài mới/7 ngày,
# và chỉ viết bài mới khi bài gần nhất đã có DUYET.md (An tạo) hoặc BO_QUA.md. Mỗi làn chỉ 1 việc cùng lúc.
# DRY_RUN=1: chỉ in việc sẽ làm, không kích hoạt workflow nào (chạy khô để kiểm logic).
set -uo pipefail
R=An-Nguyen81/annn-xuong
K=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_NHAC_THIEU_NHI
F=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_PHIM_NGAN
KHO=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KHO_SAN_PHAM.md
HOM_NAY=$(TZ=Asia/Ho_Chi_Minh date +%F)
NOW=$(date +%s)
log() { echo "[day-chuyen] $*"; }

RUNS=$(gh run list -R $R -L 60 --json workflowName,displayTitle,status,createdAt,conclusion 2>/dev/null || echo '[]')
dang_chay() {  # $1 = chuỗi cần có trong displayTitle hoặc workflowName
  echo "$RUNS" | jq -e --arg k "$1" '[.[] | select(.status!="completed") | select((.displayTitle|contains($k)) or (.workflowName|contains($k)))] | length > 0' >/dev/null
}
gio_tu_lan_cuoi() {  # số giờ kể từ lượt gần nhất có $1 trong displayTitle (999 nếu chưa có)
  t=$(echo "$RUNS" | jq -r --arg k "$1" '[.[] | select(.displayTitle|contains($k))][0].createdAt // empty')
  [ -n "$t" ] && echo $(( (NOW - $(date -d "$t" +%s)) / 3600 )) || echo 999
}
chay() { log "→ $*"; if [ "${DRY_RUN:-0}" = 1 ]; then log "   (chạy khô – không kích hoạt)"; else gh workflow run "$@" -R $R; fi; }
ds_bai() {  # thư mục TT-* sắp theo MÃ BÀI (mới nhất trước), không theo đường dẫn cha
  ls -d $K/*/TT-* 2>/dev/null | awk -F/ '{print $NF"\t"$0}' | sort -r | cut -f2
}

SP_HOM_NAY=$(grep -c "^| $HOM_NAY |" "$KHO" 2>/dev/null || echo 0)
log "Sản phẩm hôm nay trong kho: $SP_HOM_NAY"

# ===== LÀN NHẠC: viết bài → tạo nhạc → dựng MV =====
if [ -f "$K/DUNG_KENH.md" ]; then
  log "Kênh nhạc Ga Nu Na ĐÃ DỪNG theo lệnh An (DUNG_KENH.md) – bỏ qua"
elif dang_chay "tao-nhac" || dang_chay "Tao nhac" || dang_chay "am-nhac" || dang_chay "Dung MV" || dang_chay "MV3D"; then
  log "Làn nhạc đang có việc chạy – chờ"
else
  viec=""
  for d in $(ds_bai); do
    ls "$d"/song_*.json >/dev/null 2>&1 || continue
    [ -f "$d/BO_QUA.md" ] && continue
    if ! ls "$d"/audio/*.mp3 >/dev/null 2>&1; then
      if [ "$(gio_tu_lan_cuoi 'Tao nhac')" -ge 3 ]; then viec="nhac:$d"; else viec="cho"; fi; break
    fi
    ma=$(basename "$d")
    if grep "| $ma |" "$KHO" 2>/dev/null | grep -qv "bản cũ"; then continue; fi      # đã có MV trong kho
    if dang_chay "Dung MV"; then viec="cho"
    elif [ "$(gio_tu_lan_cuoi "MV3D: $d")" -ge 3 ]; then viec="mv:$d"
    else viec="cho"; fi
    break
  done
  case "$viec" in
    nhac:*) chay tao-nhac.yml -f bai="${viec#nhac:}";;
    mv:*)   log "MV kiểu cũ (nhân vật hình khối bằng code) ĐÃ TẮT theo lệnh An 14/12 – ${viec#mv:} chờ dây chuyền MV 3D mới (Flow)";;
    cho)    log "Bài đang dở (chờ nhạc/MV) – chờ";;
    *)      # không còn bài dở → cổng An duyệt + tối đa BAI_MOI_TUAN bài mới / 7 ngày (đếm theo ngày trong mã TT-YYYYMMDD)
            moi=$(ds_bai | head -1); ma_moi=$(basename "${moi:-khong-co}")
            tu_ngay=$(TZ=Asia/Ho_Chi_Minh date -d '6 days ago' +%Y%m%d)
            n_tuan=0
            for x in $(ds_bai); do
              ng=$(basename "$x" | sed -nE 's/^TT-([0-9]{8}).*/\1/p')
              [ -n "$ng" ] && [ "$ng" -ge "$tu_ngay" ] && n_tuan=$((n_tuan+1))
            done
            log "Bài mới 7 ngày qua: $n_tuan/${BAI_MOI_TUAN:-2} | bài gần nhất: $ma_moi"
            if [ -n "$moi" ] && [ ! -f "$moi/DUYET.md" ] && [ ! -f "$moi/BO_QUA.md" ]; then
              log "chờ An duyệt $ma_moi (tạo $moi/DUYET.md khi đạt, hoặc BO_QUA.md) – không viết bài mới"
            elif [ "$n_tuan" -ge "${BAI_MOI_TUAN:-2}" ]; then
              log "Đủ ${BAI_MOI_TUAN:-2} bài mới trong 7 ngày – chờ tuần sau"
            else
              chay dau-nao.yml -f tac_vu=am-nhac
            fi;;
  esac
fi

# ===== MV TẾT TỪ CLIP (19/12): nhánh clip-mv đủ mọi clip trong BẢNG DỰNG → tự dựng bản trọn bài 1 lần, QC máy đạt mới gửi Telegram. Không đăng. =====
CLIP_LOGO=$(jq -r '.clip_logo // {} | to_entries[].value' ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA/_tools/kaggle/canh_mv.json 2>/dev/null || true)  # An 19/12: clip con logo phan mem = chua co clip
CLIP_CO=$(gh api "repos/$R/contents?ref=clip-mv" --jq '.[]|.sha+" "+.name' 2>/dev/null | grep -vF "${CLIP_LOGO:-khong-co-logo}" | cut -d' ' -f2- || true)
DA_DUNG=$(gh api "repos/$R/releases/tags/mv-dung" --jq '.assets[].name' 2>/dev/null) || DA_DUNG=loi
for x in T1:TT-20261217 T2:TT-20261217-2; do
  ma=${x%%:*}; bai=${x#*:}; thieu=""; n=0
  for c in $(sed -nE 's/^\| *D[0-9]{2} *\|[^|]*\|[^|]*\| *(C[0-9]{2}|OUTRO) *\|.*/\1/p' "$K/ORIGINAL/$bai/MV_FLOW_LICH.md" | sort -u); do
    n=$((n+1)); t=${ma}_$c; [ "$c" = OUTRO ] && t=OUTRO
    echo "$CLIP_CO" | grep -qE "^$t\.(mp4|jpg|png)$" || thieu="$thieu $c"
  done
  if [ -f "$K/ORIGINAL/$bai/CHO_NHAC.md" ]; then log "MV $ma: chờ An chọn nhạc (CHO_NHAC.md)$([ -n "$thieu" ] && echo " | còn thiếu$thieu")"
  elif [ "$n" = 0 ] || [ -z "$CLIP_CO" ] || [ "$DA_DUNG" = loi ]; then log "MV $ma: không đọc được bảng dựng/clip – bỏ qua"
  elif [ -n "$thieu" ]; then log "MV $ma: còn thiếu$thieu"
  elif echo "$DA_DUNG" | grep -qx "${ma}_MV_VI.mp4"; then log "MV $ma: đã có bản trọn bài (release mv-dung)"
  elif dang_chay "MV Flow: $ma" || [ "$(gio_tu_lan_cuoi "MV Flow: $ma day_du")" -lt 6 ]; then log "MV $ma: đủ clip, đang/vừa dựng – chờ"
  else chay dung-mv-flow.yml -f bai="$bai" -f ma="$ma" -f che_do=day_du -f gui_tg=1; fi
done

# ===== PHIM GNN-001 (An 19/12 17:18: "phải ra full tập Film đầu liền"): nhánh clip-phim đủ S01–S21 → tự dựng 1 lần, QC máy đạt mới gửi Telegram. Không đăng. =====
PHIM_CO=$(gh api "repos/$R/contents/gnn001?ref=clip-phim" --jq '.[].name' 2>/dev/null || true); thieu=""
for i in $(seq -w 1 21); do echo "$PHIM_CO" | grep -qE "^S${i}b?\.mp4$" || thieu="$thieu S$i"; done
PHIM_DA=$(gh api "repos/$R/releases/tags/phim-dung" --jq '.assets[].name' 2>/dev/null) || PHIM_DA=loi
if [ -z "$PHIM_CO" ] || [ "$PHIM_DA" = loi ]; then log "Phim GNN-001: không đọc được clip/kho – bỏ qua"
elif [ -n "$thieu" ]; then log "Phim GNN-001: còn thiếu$thieu"
elif echo "$PHIM_DA" | grep -qx "GNN001_16x9.mp4"; then log "Phim GNN-001: đã có bản trọn tập (release phim-dung)"
elif dang_chay "Phim GNN-001" || [ "$(gio_tu_lan_cuoi 'Phim GNN-001: gui')" -lt 6 ]; then log "Phim GNN-001: đủ clip, đang/vừa dựng – chờ"
else chay dung-phim-gnn001.yml -f gui_tg=1; fi

# ===== LÀN PHỤ XÓM CẢNH GIÁC (An 17/12/2026: kênh phụ, KHÔNG tốn tài nguyên hệ chính → dựng trên Kaggle CPU miễn phí) =====
# Không gọi Gemini/Claude, không dùng Google Flow, không dùng GPU Kaggle của GaNuNa, không đưa video lên GitHub.
# Mỗi 24 giờ dựng 1 tập đã có mã (tập nhỏ nhất có hoathinh/build.sh mà chưa có DONE).
if [ -f "$F/DUNG_KENH.md" ]; then
  log "Xóm Cảnh Giác ĐÃ DỪNG theo lệnh An (KENH_PHIM_NGAN/DUNG_KENH.md) – bỏ qua"
elif dang_chay "Kaggle XCG"; then
  log "Kaggle XCG đang dựng – chờ"
elif [ "$(gio_tu_lan_cuoi 'Kaggle XCG')" -lt "${GIO_GIUA_2_LUOT_PHIM:-24}" ]; then
  log "Kaggle XCG vừa chạy gần đây – chờ"
else
  tap=""
  for d in $(ls -d $F/PRODUCTION/XCG-T* 2>/dev/null | sort); do
    [ -f "$d/hoathinh/build.sh" ] && [ ! -f "$d/DONE" ] || continue
    # 17/12: bo qua tap co story.js lech lines_vi.json (T02/T03 chet o main.js 'reading who') – khong dot Kaggle
    python3 scripts/kiem_xcg.py "$d/hoathinh" >/dev/null 2>&1 || { log "XCG: bỏ qua $(basename $d) – story.js lệch lines_vi.json (cần viết lại timeline)"; continue; }
    tap="$d/hoathinh"; break
  done
  if [ -n "$tap" ]; then chay kaggle-xcg.yml -f tap="$tap"; else log "XCG: không còn tập có mã chờ dựng"; fi
fi


# ===== LÀN GANUNA (cloud GPU miễn phí): Kaggle Wan 2.2 mỗi 6h, HF ZeroGPU mỗi 3h =====
G=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA
if [ -f "$G/DUNG_KENH.md" ]; then log "GaNuNa dừng"
elif [ -f "$G/_tools/TAM_DUNG_GPU_PHU.md" ]; then log "GaNuNa GPU phụ (Kaggle/HF) tạm dừng: hết cảnh – xem _tools/TAM_DUNG_GPU_PHU.md"
else
  if dang_chay "Kaggle GPU"; then log "Kaggle đang chạy – chờ"
  elif [ "$(gio_tu_lan_cuoi 'Kaggle GPU')" -ge "${GIO_KAGGLE:-6}" ]; then chay phim-kaggle-ganuna.yml; fi
  if dang_chay "HF ZeroGPU"; then log "HF đang chạy – chờ"
  elif [ "$(gio_tu_lan_cuoi 'HF ZeroGPU')" -ge "${GIO_HF:-3}" ]; then chay hf-wan-ganuna.yml; fi
fi

# ===== BÁO CÁO TĂNG TRƯỞNG: 1 lần/ngày khoảng 8h sáng VN =====
if [ "$(TZ=Asia/Ho_Chi_Minh date +%H)" = "08" ] && [ "$(gio_tu_lan_cuoi 'Thong ke kenh')" -ge 20 ]; then chay thong-ke-kenh.yml; fi

# ===== TỔNG HỢP: Chủ nhật ~10h VN, mỗi tuần 1 lần. Kênh tiếng Việt → chỉ bản VI.
# tong-hop.yml tự chặn khi chưa có ≥ 6 bài ĐÃ ĐĂNG của kênh (KHO_SAN_PHAM.md) – xem LUAT_KIEM_TIEN.md
if [ "$(TZ=Asia/Ho_Chi_Minh date +%u%H)" = "710" ] && [ "$(gio_tu_lan_cuoi 'Tong hop')" -ge 100 ]; then chay tong-hop.yml -f lang=VI; fi
