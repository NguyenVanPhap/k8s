#!/usr/bin/env bash
# grader.sh - PVC (Advanced): Persisted data survives Pod restart
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-pvc-advanced"

printf "${C_BOLD}Grading: PVC (Advanced): Persisted data survives Pod restart${C_RST}\n"
section "PVC [ns: lab-pvc-advanced]"

check_r1() {
  pvc_bound state
}
grade "PVC \`state\` is Bound" check_r1
check_r2() {
  field_eq deployment keeper '{.spec.template.spec.volumes[0].persistentVolumeClaim.claimName}' 'state' \
    && field_eq deployment keeper '{.spec.template.spec.containers[0].volumeMounts[0].mountPath}' '/data'
}
grade "Deployment \`keeper\` mounts PVC state at /data" check_r2
check_r3() {
  deploy_available keeper
}
grade "Deployment \`keeper\` is available" check_r3

lab_summary
