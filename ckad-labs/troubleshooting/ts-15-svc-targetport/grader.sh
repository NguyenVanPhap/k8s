#!/usr/bin/env bash
# grader.sh - TS-15: Service points at the wrong targetPort
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-svc-targetport"

printf "${C_BOLD}Grading: TS-15: Service points at the wrong targetPort${C_RST}\n"
section "Service / targetPort [ns: ts-svc-targetport]"

check_r1() {
  field_eq service web '{.spec.ports[0].targetPort}' '80'
}
grade "Service \`web\` targetPort is 80" check_r1
check_r2() {
  endpoints_present web
}
grade "Service \`web\` has at least one endpoint" check_r2

lab_summary
