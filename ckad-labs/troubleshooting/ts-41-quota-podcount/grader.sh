#!/usr/bin/env bash
# grader.sh - TS-41: Pod-count quota blocks replicas
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-quota-pods"

printf "${C_BOLD}Grading: TS-41: Pod-count quota blocks replicas${C_RST}\n"
section "General / ResourceQuota [ns: ts-quota-pods]"

check_r1() {
  field_eq deployment web '{.spec.replicas}' '1'
}
grade "Deployment \`web\` is scaled to 1 replica" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2

lab_summary
