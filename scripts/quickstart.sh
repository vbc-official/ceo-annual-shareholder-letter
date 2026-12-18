#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="498"
SKILL_SLUG="ceo-annual-shareholder-letter"
REPO_URL="https://github.com/vbc-official/ceo-annual-shareholder-letter.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Số liệu tài chính & Vận hành cả năm" "Doanh thu, lợi nhuận, dòng tiền, số lượng khách hàng, chỉ số giữ chân và các cột mốc lớn."
  printf '  - %s: %s\n' "Top 3 thành tựu & Top 3 sai lầm/chưa đạt" "Những quyết định đúng đắn nhất và những bài học đắt giá nhất trong năm qua."
  printf '  - %s: %s\n' "Bối cảnh ngành & Chiến lược năm tới" "Xu hướng thị trường năm mới và 3-4 ưu tiên chiến lược trọng tâm (từ OGSM)."
  printf '  - %s: %s\n' "Đối tượng nhận thư" "Viết bản chính cho Cổ đông/Nhà đầu tư, hay bản điều chỉnh phù hợp để gửi toàn thể Nhân viên và Đối tác chiến lược."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản thảo hoàn chỉnh Thư gửi Cổ đông / Nhà đầu tư (đầy đủ số liệu tài chính & chiến lược)."
  printf '%s\n' "2. [ ] Phiên bản điều chỉnh gửi Toàn thể Nhân sự & Đối tác (bảo mật số liệu nhạy cảm)."
  printf '%s\n' "3. [ ] Bảng đối chiếu số liệu trong thư với Báo cáo tài chính năm."
  printf '%s\n' "4. [ ] Kế hoạch phát hành (Email, Town Hall meeting, Báo cáo thường niên)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
