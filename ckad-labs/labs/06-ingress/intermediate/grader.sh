#!/usr/bin/env bash
# grader.sh - Ingress (Intermediate): Path-based fanout
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-ing-intermediate"

printf "${C_BOLD}Grading: Ingress (Intermediate): Path-based fanout${C_RST}\n"
section "Ingress [ns: lab-ing-intermediate]"

check_r1() {
  field_eq ingress fanout '{.spec.rules[0].http.paths[?(@.path=="/app1")].backend.service.name}' 'app1' \
    && field_eq ingress fanout '{.spec.rules[0].http.paths[?(@.path=="/app1")].backend.service.port.number}' '80'
}
grade "Ingress \`fanout\` /app1 -> app1:80" check_r1
check_r2() {
  field_eq ingress fanout '{.spec.rules[0].http.paths[?(@.path=="/app2")].backend.service.name}' 'app2' \
    && field_eq ingress fanout '{.spec.rules[0].http.paths[?(@.path=="/app2")].backend.service.port.number}' '80'
}
grade "Ingress \`fanout\` /app2 -> app2:80" check_r2
check_r3() {
  field_eq ingress fanout '{.spec.rules[0].host}' 'shop.local'
}
grade "Ingress host is shop.local" check_r3

lab_summary
