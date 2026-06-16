#!/usr/bin/env bash
# grader.sh - TS-03: Pod Pending due to nodeSelector
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-pod-pending"

printf "${C_BOLD}Grading: TS-03: Pod Pending due to nodeSelector${C_RST}\n"
section "Pod / scheduling [ns: ts-pod-pending]"

check_r1() {
  [ -z "$(jp pod app '{.spec.nodeSelector.disktype}')" ]
}
grade "Pod \`app\` has no impossible nodeSelector" check_r1
check_r2() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r2

lab_summary
