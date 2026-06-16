#!/usr/bin/env bash
# grader.sh - TS-13: Secret volume mounted at the wrong path
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-secret-path"

printf "${C_BOLD}Grading: TS-13: Secret volume mounted at the wrong path${C_RST}\n"
section "Secret / volume [ns: ts-secret-path]"

check_r1() {
  field_eq pod app '{.spec.containers[0].volumeMounts[0].mountPath}' '/etc/secret'
}
grade "Secret volume mounts at /etc/secret" check_r1
check_r2() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r2

lab_summary
