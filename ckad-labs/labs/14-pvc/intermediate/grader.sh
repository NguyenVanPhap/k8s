#!/usr/bin/env bash
# grader.sh - PVC (Intermediate): Mount a claim in a Pod
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-pvc-intermediate"

printf "${C_BOLD}Grading: PVC (Intermediate): Mount a claim in a Pod${C_RST}\n"
section "PVC [ns: lab-pvc-intermediate]"

check_r1() {
  pvc_bound data
}
grade "PVC \`data\` is Bound" check_r1
check_r2() {
  field_eq pod writer '{.spec.volumes[0].persistentVolumeClaim.claimName}' 'data' \
    && field_eq pod writer '{.spec.containers[0].volumeMounts[0].mountPath}' '/srv'
}
grade "Pod \`writer\` mounts PVC data at /srv" check_r2
check_r3() {
  pod_running writer
}
grade "Pod \`writer\` is Running" check_r3

lab_summary
