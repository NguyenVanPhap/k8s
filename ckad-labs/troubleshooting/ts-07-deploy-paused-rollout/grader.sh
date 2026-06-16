#!/usr/bin/env bash
# grader.sh - TS-07: Deployment rollout is paused
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-deploy-paused"

printf "${C_BOLD}Grading: TS-07: Deployment rollout is paused${C_RST}\n"
section "Deployment / rollout [ns: ts-deploy-paused]"

check_r1() {
  [ "$(jp deployment web '{.spec.paused}')" != 'true' ]
}
grade "Deployment \`web\` is not paused" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2

lab_summary
