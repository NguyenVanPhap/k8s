#!/usr/bin/env bash
# grader.sh - Deployment (Advanced): Rollout undo and update strategy
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-deploy-advanced"

printf "${C_BOLD}Grading: Deployment (Advanced): Rollout undo and update strategy${C_RST}\n"
section "Deployment [ns: lab-deploy-advanced]"

check_r1() {
  field_eq deployment web '{.spec.template.spec.containers[0].image}' 'nginx:1.27'
}
grade "Deployment \`web\` image restored to nginx:1.27" check_r1
check_r2() {
  field_eq deployment web '{.spec.strategy.type}' 'RollingUpdate' \
    && field_eq deployment web '{.spec.strategy.rollingUpdate.maxSurge}' '1' \
    && field_eq deployment web '{.spec.strategy.rollingUpdate.maxUnavailable}' '0'
}
grade "Strategy is RollingUpdate with maxSurge=1, maxUnavailable=0" check_r2
check_r3() {
  deploy_available web
}
grade "Deployment \`web\` is fully available" check_r3

lab_summary
