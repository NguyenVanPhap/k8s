#!/usr/bin/env bash
# grader.sh - TS-02: Pod in CrashLoopBackOff
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-pod-crashloop"

printf "${C_BOLD}Grading: TS-02: Pod in CrashLoopBackOff${C_RST}\n"
section "Pod / crashloop [ns: ts-pod-crashloop]"

check_r1() {
  pod_running worker
}
grade "Pod \`worker\` is Running" check_r1
check_r2() {
  restarts_zero 'app=worker'
}
grade "Pod \`worker\` has 0 restarts (stable)" check_r2

lab_summary
