#!/usr/bin/env bash
# grader.sh - Liveness Probe (Advanced): TCP liveness on a Deployment
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-liveness-advanced"

printf "${C_BOLD}Grading: Liveness Probe (Advanced): TCP liveness on a Deployment${C_RST}\n"
section "Liveness Probe [ns: lab-liveness-advanced]"

check_r1() {
  field_eq deployment web '{.spec.template.spec.containers[0].livenessProbe.tcpSocket.port}' '80'
}
grade "Deployment \`web\` has a TCP liveness probe on port 80" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2
check_r3() {
  restarts_zero 'app=web'
}
grade "\`web\` Pods have 0 restarts" check_r3

lab_summary
