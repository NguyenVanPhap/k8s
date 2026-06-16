#!/usr/bin/env bash
# grader.sh - TS-39: Pods rejected - ResourceQuota requires requests
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-quota-requests"

printf "${C_BOLD}Grading: TS-39: Pods rejected - ResourceQuota requires requests${C_RST}\n"
section "General / ResourceQuota [ns: ts-quota-requests]"

check_r1() {
  field_eq deployment web '{.spec.template.spec.containers[0].resources.requests.cpu}' '50m' \
    && field_eq deployment web '{.spec.template.spec.containers[0].resources.requests.memory}' '64Mi'
}
grade "Container sets cpu=50m and memory=64Mi requests" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2

lab_summary
