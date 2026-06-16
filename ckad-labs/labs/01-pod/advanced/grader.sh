#!/usr/bin/env bash
# grader.sh - Pod (Advanced): command/args and securityContext
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-pod-advanced"

printf "${C_BOLD}Grading: Pod (Advanced): command/args and securityContext${C_RST}\n"
section "Pod [ns: lab-pod-advanced]"

check_r1() {
  field_eq pod secure '{.spec.securityContext.runAsUser}' '1000'
}
grade "Pod \`secure\` runAsUser is 1000" check_r1
check_r2() {
  field_eq pod secure '{.spec.containers[0].securityContext.allowPrivilegeEscalation}' 'false'
}
grade "Container disables privilege escalation" check_r2
check_r3() {
  field_eq pod secure '{.spec.containers[0].command[0]}' 'sh' \
    && field_contains pod secure '{.spec.containers[0].args[0]}' 'sleep 3600'
}
grade "Pod uses command sh -c and args" check_r3
check_r4() {
  field_eq pod secure '{.spec.restartPolicy}' 'OnFailure'
}
grade "Pod restartPolicy is OnFailure" check_r4
check_r5() {
  pod_running secure
}
grade "Pod \`secure\` is Running" check_r5

lab_summary
