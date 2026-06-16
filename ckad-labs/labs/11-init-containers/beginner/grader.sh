#!/usr/bin/env bash
# grader.sh - Init Containers (Beginner): One init that waits
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-init-beginner"

printf "${C_BOLD}Grading: Init Containers (Beginner): One init that waits${C_RST}\n"
section "Init Containers [ns: lab-init-beginner]"

check_r1() {
  field_eq pod app '{.spec.initContainers[0].name}' 'wait'
}
grade "Pod \`app\` has an init container named wait" check_r1
check_r2() {
  init_completed app
}
grade "Init container completed (exit 0)" check_r2
check_r3() {
  pod_ready app
}
grade "Pod \`app\` is Ready" check_r3

lab_summary
