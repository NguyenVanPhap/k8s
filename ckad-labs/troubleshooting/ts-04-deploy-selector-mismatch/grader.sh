#!/usr/bin/env bash
# grader.sh - TS-04: Deployment selector/template label mismatch
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-deploy-selector"

printf "${C_BOLD}Grading: TS-04: Deployment selector/template label mismatch${C_RST}\n"
section "Deployment / selector [ns: ts-deploy-selector]"

check_r1() {
  field_eq deployment web '{.spec.template.metadata.labels.app}' 'web'
}
grade "Pod template label app=web matches the selector" check_r1
check_r2() {
  deploy_available web
}
grade "Deployment \`web\` is available" check_r2

lab_summary
