#!/usr/bin/env bash
# grader.sh - TS-27: Pod stuck in Init (init never completes)
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-init-stuck"

printf "${C_BOLD}Grading: TS-27: Pod stuck in Init (init never completes)${C_RST}\n"
section "Init / completion [ns: ts-init-stuck]"

check_r1() {
  init_completed app
}
grade "Init container completed (exit 0)" check_r1
check_r2() {
  pod_ready app
}
grade "Pod \`app\` is Ready" check_r2

lab_summary
