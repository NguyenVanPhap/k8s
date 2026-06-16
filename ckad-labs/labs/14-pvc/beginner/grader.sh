#!/usr/bin/env bash
# grader.sh - PVC (Beginner): Create and bind a claim
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-pvc-beginner"

printf "${C_BOLD}Grading: PVC (Beginner): Create and bind a claim${C_RST}\n"
section "PVC [ns: lab-pvc-beginner]"

check_r1() {
  field_eq pvc data '{.spec.resources.requests.storage}' '128Mi' \
    && field_contains pvc data '{.spec.accessModes[0]}' 'ReadWriteOnce'
}
grade "PVC \`data\` requests 128Mi ReadWriteOnce" check_r1
check_r2() {
  pvc_bound data
}
grade "PVC \`data\` is Bound" check_r2

lab_summary
