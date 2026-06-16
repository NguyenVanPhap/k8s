#!/usr/bin/env bash
# grader.sh - Readiness Probe (Intermediate): exec readiness gate
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-readiness-intermediate"

printf "${C_BOLD}Grading: Readiness Probe (Intermediate): exec readiness gate${C_RST}\n"
section "Readiness Probe [ns: lab-readiness-intermediate]"

check_r1() {
  field_contains pod gate '{.spec.containers[0].readinessProbe.exec.command[*]}' '/tmp/ready'
}
grade "Readiness probe uses exec \`cat /tmp/ready\`" check_r1
check_r2() {
  pod_ready gate
}
grade "Pod \`gate\` eventually becomes Ready" check_r2

lab_summary
