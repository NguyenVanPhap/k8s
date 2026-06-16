#!/usr/bin/env bash
# grader.sh - TS-17: Ingress points at a non-existent backend Service
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-ing-backend"

printf "${C_BOLD}Grading: TS-17: Ingress points at a non-existent backend Service${C_RST}\n"
section "Ingress / backend [ns: ts-ing-backend]"

check_r1() {
  field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.name}' 'web'
}
grade "Ingress backend service name is web" check_r1
check_r2() {
  endpoints_present web
}
grade "Service \`web\` has at least one endpoint" check_r2

lab_summary
