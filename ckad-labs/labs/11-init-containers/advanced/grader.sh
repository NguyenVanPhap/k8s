#!/usr/bin/env bash
# grader.sh - Init Containers (Advanced): Two ordered inits
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-init-advanced"

printf "${C_BOLD}Grading: Init Containers (Advanced): Two ordered inits${C_RST}\n"
section "Init Containers [ns: lab-init-advanced]"

check_r1() {
  field_eq pod app '{.spec.initContainers[0].name}' 'step1' \
    && field_eq pod app '{.spec.initContainers[1].name}' 'step2'
}
grade "Pod has init containers step1 then step2 in order" check_r1
check_r2() {
  init_completed app
}
grade "All init containers completed" check_r2
check_r3() {
  pod_ready app
}
grade "Pod \`app\` is Ready" check_r3

lab_summary
