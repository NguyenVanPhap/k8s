#!/usr/bin/env bash
# grader.sh - Startup Probe (Advanced): all three probes together
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-startup-advanced"

printf "${C_BOLD}Grading: Startup Probe (Advanced): all three probes together${C_RST}\n"
section "Startup Probe [ns: lab-startup-advanced]"

check_r1() {
  probe_set deployment web startup \
    && probe_set deployment web readiness \
    && probe_set deployment web liveness
}
grade "Deployment \`web\` has startup, readiness and liveness probes" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2
check_r3() {
  restarts_zero 'app=web'
}
grade "\`web\` Pods have 0 restarts" check_r3

lab_summary
