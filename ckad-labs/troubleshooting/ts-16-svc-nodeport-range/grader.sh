#!/usr/bin/env bash
# grader.sh - TS-16: NodePort out of valid range
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-svc-nodeport"

printf "${C_BOLD}Grading: TS-16: NodePort out of valid range${C_RST}\n"
section "Service / NodePort [ns: ts-svc-nodeport]"

check_r1() {
  field_eq service web-np '{.spec.type}' 'NodePort' \
    && field_eq service web-np '{.spec.ports[0].nodePort}' '30080'
}
grade "Service \`web-np\` is NodePort with nodePort 30080" check_r1
check_r2() {
  endpoints_present web-np
}
grade "Service \`web-np\` has at least one endpoint" check_r2

lab_summary
