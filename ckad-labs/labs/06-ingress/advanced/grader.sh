#!/usr/bin/env bash
# grader.sh - Ingress (Advanced): Exact path + default backend
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-ing-advanced"

printf "${C_BOLD}Grading: Ingress (Advanced): Exact path + default backend${C_RST}\n"
section "Ingress [ns: lab-ing-advanced]"

check_r1() {
  field_eq ingress web '{.spec.ingressClassName}' 'nginx'
}
grade "Ingress \`web\` ingressClassName is nginx" check_r1
check_r2() {
  field_eq ingress web '{.spec.rules[0].http.paths[0].path}' '/healthz' \
    && field_eq ingress web '{.spec.rules[0].http.paths[0].pathType}' 'Exact'
}
grade "Path /healthz uses pathType Exact" check_r2
check_r3() {
  field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.name}' 'web' \
    && field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
}
grade "Backend is web:80" check_r3

lab_summary
