#!/usr/bin/env bash
# grader.sh - Liveness Probe (Intermediate): exec with thresholds
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-liveness-intermediate"

printf "${C_BOLD}Grading: Liveness Probe (Intermediate): exec with thresholds${C_RST}\n"
section "Liveness Probe [ns: lab-liveness-intermediate]"

check_r1() {
  field_contains pod health '{.spec.containers[0].livenessProbe.exec.command[*]}' '/tmp/alive'
}
grade "Liveness probe uses exec \`test -f /tmp/alive\`" check_r1
check_r2() {
  field_eq pod health '{.spec.containers[0].livenessProbe.failureThreshold}' '3'
}
grade "Liveness failureThreshold is 3" check_r2
check_r3() {
  pod_running health && restarts_zero 'app=health'
}
grade "Pod \`health\` Running with 0 restarts" check_r3

lab_summary
