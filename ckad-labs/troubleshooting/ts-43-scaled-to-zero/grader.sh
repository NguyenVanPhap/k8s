#!/usr/bin/env bash
# grader.sh - TS-43: Deployment scaled to zero
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-scaled-zero"

printf "${C_BOLD}Grading: TS-43: Deployment scaled to zero${C_RST}\n"
section "General / scale [ns: ts-scaled-zero]"

check_r1() {
  field_eq deployment web '{.spec.replicas}' '2'
}
grade "Deployment \`web\` has 2 replicas" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2

lab_summary
