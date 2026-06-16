#!/usr/bin/env bash
# grader.sh - Service (Advanced): Multi-port with named targetPort
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-svc-advanced"

printf "${C_BOLD}Grading: Service (Advanced): Multi-port with named targetPort${C_RST}\n"
section "Service [ns: lab-svc-advanced]"

check_r1() {
  field_eq service web '{.spec.ports[?(@.name=="http")].port}' '80' \
    && field_eq service web '{.spec.ports[?(@.name=="http")].targetPort}' 'http'
}
grade "Service \`web\` http port 80 -> targetPort http" check_r1
check_r2() {
  field_eq service web '{.spec.ports[?(@.name=="metrics")].port}' '9090' \
    && field_eq service web '{.spec.ports[?(@.name=="metrics")].targetPort}' 'metrics'
}
grade "Service \`web\` metrics port 9090 -> targetPort metrics" check_r2
check_r3() {
  endpoints_present web
}
grade "Service \`web\` has at least one endpoint" check_r3

lab_summary
