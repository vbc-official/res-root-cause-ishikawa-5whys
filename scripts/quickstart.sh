#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="473"
SKILL_SLUG="res-root-cause-ishikawa-5whys"
REPO_URL="https://github.com/vbc-official/res-root-cause-ishikawa-5whys.git"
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
  printf '  - %s: %s\n' "Problem Statement" "Specific, measurable defect, incident, or performance gap (what, where, when, magnitude)."
  printf '  - %s: %s\n' "Incident Timeline & Evidence" "Logs, metrics, operator observations, or defect records."
  printf '  - %s: %s\n' "System Domain" "Software/SRE, manufacturing, service operations, or business process (selects Fishbone categories)."
  printf '  - %s: %s\n' "Scope Boundary" "Whether corrective actions cover immediate containment, systemic fixes, or both."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Measurable problem statement and containment summary."
  printf '%s\n' "2. [ ] Structured Fishbone (Ishikawa) diagram across 6 categories."
  printf '%s\n' "3. [ ] Evidence-backed 5-Whys chains for all validated contributing branches."
  printf '%s\n' "4. [ ] Prioritized CAPA action plan with owners, deadlines, and verification checks."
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
