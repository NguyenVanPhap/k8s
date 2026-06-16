#!/usr/bin/env bash
# grader.sh - TS-36: Pod references the wrong PVC name
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-pvc-claim"

printf "${C_BOLD}Grading: TS-36: Pod references the wrong PVC name${C_RST}\n"
section "PVC / claim [ns: ts-pvc-claim]"

check_r1() {
  field_eq pod writer '{.spec.volumes[0].persistentVolumeClaim.claimName}' 'app-data'
}
grade "Pod references PVC app-data" check_r1
check_r2() {
  pod_running writer
}
grade "Pod \`writer\` is Running" check_r2

lab_summary
