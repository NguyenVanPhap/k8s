#!/usr/bin/env bash
# grader.sh - Ingress (Beginner): Single host rule
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-ing-beginner"

printf "${C_BOLD}Grading: Ingress (Beginner): Single host rule${C_RST}\n"
section "Ingress [ns: lab-ing-beginner]"

check_r1() {
  field_eq ingress web '{.spec.rules[0].host}' 'web.local'
}
grade "Ingress \`web\` host is web.local" check_r1
check_r2() {
  field_eq ingress web '{.spec.rules[0].http.paths[0].path}' '/' \
    && field_eq ingress web '{.spec.rules[0].http.paths[0].pathType}' 'Prefix' \
    && field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.name}' 'web'
}
grade "Ingress \`web\` path / Prefix -> web:80" check_r2
check_r3() {
  field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
}
grade "Ingress backend port is 80" check_r3

lab_summary
