#!/usr/bin/env bash
# grader.sh - TS-05: Deployment rollout stuck on a bad image
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-deploy-image"

printf "${C_BOLD}Grading: TS-05: Deployment rollout stuck on a bad image${C_RST}\n"
section "Deployment / rollout [ns: ts-deploy-image]"

check_r1() {
  field_eq deployment api '{.spec.template.spec.containers[0].image}' 'nginx:1.27'
}
grade "Deployment \`api\` uses a valid image" check_r1
check_r2() {
  deploy_available api
}
grade "Deployment \`api\` is available (3/3)" check_r2

lab_summary
