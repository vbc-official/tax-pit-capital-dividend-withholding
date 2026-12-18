#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="042"
SKILL_SLUG="tax-pit-capital-dividend-withholding"
REPO_URL="https://github.com/vbc-official/tax-pit-capital-dividend-withholding.git"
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
  printf '  - %s: %s\n' "Loại giao dịch vốn" "Chia cổ tức/lợi nhuận bằng tiền, chia cổ tức bằng cổ phiếu, trả lãi vay cá nhân hay chuyển nhượng vốn."
  printf '  - %s: %s\n' "Nghị quyết ĐHĐCĐ / HĐTV" "Quyết định chia cổ tức/lợi nhuận, ngày chi trả thực tế và danh sách cá nhân thụ hưởng."
  printf '  - %s: %s\n' "Hợp đồng chuyển nhượng vốn" "Giá chuyển nhượng, giá vốn ban đầu (theo sổ sách/giấy chứng nhận góp vốn) và chi phí chuyển nhượng hợp lệ."
  printf '  - %s: %s\n' "Trạng thái cư trú & loại hình DN" "Cá nhân cư trú hay không cư trú; Công ty TNHH 1TV hay 2TV trở lên / Công ty cổ phần."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tính khấu trừ thuế TNCN 5% đầu tư vốn (cổ tức/lãi vay) và Tờ khai 06/TNCN."
  printf '%s\n' "2. [ ] Hồ sơ kê khai chuyển nhượng vốn Mẫu 04/CNV-TNCN (kèm hợp đồng và chứng từ chứng minh giá vốn)."
  printf '%s\n' "3. [ ] Giấy nộp tiền NSNN đúng tiểu mục (1004 cho đầu tư vốn, 1005 cho chuyển nhượng vốn)."
  printf '%s\n' "4. [ ] Chứng từ khấu trừ thuế TNCN điện tử (nếu cá nhân yêu cầu)."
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
