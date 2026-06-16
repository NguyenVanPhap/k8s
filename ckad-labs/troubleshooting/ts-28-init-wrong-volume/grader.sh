#!/usr/bin/env bash
# grader.sh - TS-28: Init writes to a path the app can't see
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-init-volume"

printf "${C_BOLD}Grading: TS-28: Init writes to a path the app can't see${C_RST}\n"
section "Init / volume [ns: ts-init-volume]"

check_r1() {
  field_eq pod web '{.spec.initContainers[0].volumeMounts[0].mountPath}' '/work'
}
grade "Init container mounts content at /work" check_r1
check_r2() {
  pod_running web
}
grade "Pod \`web\` is Running" check_r2

lab_summary
