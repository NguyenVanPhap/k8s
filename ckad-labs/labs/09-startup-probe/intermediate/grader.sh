#!/usr/bin/env bash
# grader.sh - Startup Probe (Intermediate): protect a slow starter
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-startup-intermediate"

printf "${C_BOLD}Grading: Startup Probe (Intermediate): protect a slow starter${C_RST}\n"
section "Startup Probe [ns: lab-startup-intermediate]"

check_r1() {
  field_contains pod slow '{.spec.containers[0].startupProbe.exec.command[*]}' '/tmp/up'
}
grade "Startup probe checks /tmp/up" check_r1
check_r2() {
  field_contains pod slow '{.spec.containers[0].livenessProbe.exec.command[*]}' '/tmp/up'
}
grade "Liveness probe checks /tmp/up" check_r2
check_r3() {
  pod_running slow && restarts_zero 'app=slow'
}
grade "Pod \`slow\` Running with 0 restarts" check_r3

lab_summary
