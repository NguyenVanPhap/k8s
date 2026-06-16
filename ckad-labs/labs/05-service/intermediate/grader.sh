#!/usr/bin/env bash
# grader.sh - Service (Intermediate): NodePort service
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-svc-intermediate"

printf "${C_BOLD}Grading: Service (Intermediate): NodePort service${C_RST}\n"
section "Service [ns: lab-svc-intermediate]"

check_r1() {
  field_eq service web-np '{.spec.type}' 'NodePort'
}
grade "Service \`web-np\` is type NodePort" check_r1
check_r2() {
  field_eq service web-np '{.spec.ports[0].nodePort}' '30080'
}
grade "Service \`web-np\` nodePort is 30080" check_r2
check_r3() {
  endpoints_present web-np
}
grade "Service \`web-np\` has at least one endpoint" check_r3

lab_summary
