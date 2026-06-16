#!/usr/bin/env bash
# grader.sh - TS-18: Ingress backend uses the wrong Service port
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-ing-port"

printf "${C_BOLD}Grading: TS-18: Ingress backend uses the wrong Service port${C_RST}\n"
section "Ingress / port [ns: ts-ing-port]"

check_r1() {
  field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
}
grade "Ingress backend port is 80" check_r1

lab_summary
