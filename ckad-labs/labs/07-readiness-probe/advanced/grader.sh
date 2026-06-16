#!/usr/bin/env bash
# grader.sh - Readiness Probe (Advanced): gate Service endpoints
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-readiness-advanced"

printf "${C_BOLD}Grading: Readiness Probe (Advanced): gate Service endpoints${C_RST}\n"
section "Readiness Probe [ns: lab-readiness-advanced]"

check_r1() {
  probe_set deployment web readiness
}
grade "Deployment \`web\` has a readiness probe" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2
check_r3() {
  field_eq service web '{.spec.selector.app}' 'web' \
    && endpoints_present web
}
grade "Service \`web\` selects app=web and has endpoints" check_r3

lab_summary
