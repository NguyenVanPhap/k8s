#!/usr/bin/env bash
# grader.sh - Deployment (Beginner): Create and scale
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-deploy-beginner"

printf "${C_BOLD}Grading: Deployment (Beginner): Create and scale${C_RST}\n"
section "Deployment [ns: lab-deploy-beginner]"

check_r1() {
  res_exists deployment web
}
grade "Deployment \`web\` exists" check_r1
check_r2() {
  field_eq deployment web '{.spec.template.spec.containers[0].image}' 'nginx:1.27'
}
grade "Deployment \`web\` uses image nginx:1.27" check_r2
check_r3() {
  field_eq deployment web '{.spec.replicas}' '4'
}
grade "Deployment \`web\` is scaled to 4 replicas" check_r3
check_r4() {
  deploy_available web
}
grade "Deployment \`web\` is fully available" check_r4

lab_summary
