#!/usr/bin/env bash
# grader.sh - Deployment (Intermediate): Rolling update of the image
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-deploy-intermediate"

printf "${C_BOLD}Grading: Deployment (Intermediate): Rolling update of the image${C_RST}\n"
section "Deployment [ns: lab-deploy-intermediate]"

check_r1() {
  field_eq deployment web '{.spec.template.spec.containers[0].image}' 'nginx:1.27'
}
grade "Deployment \`web\` now uses image nginx:1.27" check_r1
check_r2() {
  field_eq deployment web '{.spec.replicas}' '3'
}
grade "Deployment \`web\` still has 3 replicas" check_r2
check_r3() {
  deploy_available web
}
grade "Deployment \`web\` is fully available" check_r3

lab_summary
