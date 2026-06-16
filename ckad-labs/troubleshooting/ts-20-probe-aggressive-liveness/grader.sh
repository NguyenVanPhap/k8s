#!/usr/bin/env bash
# grader.sh - TS-20: Liveness probe too aggressive (restarts)
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-probe-liveness"

printf "${C_BOLD}Grading: TS-20: Liveness probe too aggressive (restarts)${C_RST}\n"
section "Probes / liveness [ns: ts-probe-liveness]"

check_r1() {
  field_eq deployment web '{.spec.template.spec.containers[0].livenessProbe.httpGet.path}' '/'
}
grade "Liveness path is /" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2
check_r3() {
  restarts_zero 'app=web'
}
grade "\`web\` Pods have 0 restarts" check_r3

lab_summary
