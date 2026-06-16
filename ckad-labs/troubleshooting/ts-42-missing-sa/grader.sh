#!/usr/bin/env bash
# grader.sh - TS-42: Deployment references a missing ServiceAccount
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-missing-sa"

printf "${C_BOLD}Grading: TS-42: Deployment references a missing ServiceAccount${C_RST}\n"
section "General / ServiceAccount [ns: ts-missing-sa]"

check_r1() {
  res_exists serviceaccount deploy-bot
}
grade "ServiceAccount \`deploy-bot\` exists" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2

lab_summary
