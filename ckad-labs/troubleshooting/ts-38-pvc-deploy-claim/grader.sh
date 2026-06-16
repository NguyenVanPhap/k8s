#!/usr/bin/env bash
# grader.sh - TS-38: Deployment references a missing PVC
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-pvc-deploy"

printf "${C_BOLD}Grading: TS-38: Deployment references a missing PVC${C_RST}\n"
section "PVC / deployment [ns: ts-pvc-deploy]"

check_r1() {
  field_eq deployment keeper '{.spec.template.spec.volumes[0].persistentVolumeClaim.claimName}' 'state'
}
grade "Deployment references PVC state" check_r1
check_r2() {
  deploy_available keeper
}
grade "Deployment \`keeper\` is available" check_r2

lab_summary
