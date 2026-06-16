#!/usr/bin/env bash
# grader.sh - TS-12: Pod references a Secret that does not exist
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-secret-missing"

printf "${C_BOLD}Grading: TS-12: Pod references a Secret that does not exist${C_RST}\n"
section "Secret / missing [ns: ts-secret-missing]"

check_r1() {
  field_nonempty secret api-cred '{.data.API_KEY}'
}
grade "Secret \`api-cred\` exists with key API_KEY" check_r1
check_r2() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r2

lab_summary
