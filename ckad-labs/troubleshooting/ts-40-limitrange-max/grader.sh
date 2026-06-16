#!/usr/bin/env bash
# grader.sh - TS-40: Container exceeds LimitRange maximum
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-limitrange"

printf "${C_BOLD}Grading: TS-40: Container exceeds LimitRange maximum${C_RST}\n"
section "General / LimitRange [ns: ts-limitrange]"

check_r1() {
  field_eq deployment web '{.spec.template.spec.containers[0].resources.limits.cpu}' '100m'
}
grade "Container CPU limit is 100m" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2

lab_summary
