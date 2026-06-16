#!/usr/bin/env bash
# grader.sh - TS-14: Service has no endpoints (selector mismatch)
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-svc-selector"

printf "${C_BOLD}Grading: TS-14: Service has no endpoints (selector mismatch)${C_RST}\n"
section "Service / selector [ns: ts-svc-selector]"

check_r1() {
  field_eq service web '{.spec.selector.app}' 'web'
}
grade "Service \`web\` selector is app=web" check_r1
check_r2() {
  endpoints_present web
}
grade "Service \`web\` has at least one endpoint" check_r2

lab_summary
