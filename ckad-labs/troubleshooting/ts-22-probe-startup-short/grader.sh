#!/usr/bin/env bash
# grader.sh - TS-22: Startup probe budget too short
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-probe-startup"

printf "${C_BOLD}Grading: TS-22: Startup probe budget too short${C_RST}\n"
section "Probes / startup [ns: ts-probe-startup]"

check_r1() {
  field_gte pod slow '{.spec.containers[0].startupProbe.failureThreshold}' 10
}
grade "Startup failureThreshold is at least 10" check_r1
check_r2() {
  pod_running slow && restarts_zero 'app=slow'
}
grade "Pod \`slow\` Running with 0 restarts" check_r2

lab_summary
