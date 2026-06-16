#!/usr/bin/env bash
# grader.sh - TS-06: Deployment Pods Pending (impossible resource request)
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-deploy-resources"

printf "${C_BOLD}Grading: TS-06: Deployment Pods Pending (impossible resource request)${C_RST}\n"
section "Deployment / resources [ns: ts-deploy-resources]"

check_r1() {
  field_eq deployment heavy '{.spec.template.spec.containers[0].resources.requests.memory}' '64Mi'
}
grade "Memory request is 64Mi" check_r1
check_r2() {
  deploy_available heavy
}
grade "Deployment \`heavy\` is available" check_r2

lab_summary
