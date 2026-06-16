#!/usr/bin/env bash
# grader.sh - Service (Beginner): Expose a Deployment with ClusterIP
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-svc-beginner"

printf "${C_BOLD}Grading: Service (Beginner): Expose a Deployment with ClusterIP${C_RST}\n"
section "Service [ns: lab-svc-beginner]"

check_r1() {
  field_eq service web '{.spec.type}' 'ClusterIP' \
    && field_eq service web '{.spec.selector.app}' 'web'
}
grade "Service \`web\` is ClusterIP selecting app=web" check_r1
check_r2() {
  field_eq service web '{.spec.ports[0].port}' '80' \
    && field_eq service web '{.spec.ports[0].targetPort}' '80'
}
grade "Service \`web\` exposes port 80 -> targetPort 80" check_r2
check_r3() {
  endpoints_present web
}
grade "Service \`web\` has at least one endpoint" check_r3

lab_summary
