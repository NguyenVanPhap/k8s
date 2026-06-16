#!/usr/bin/env bash
# grader.sh - TS-24: Sidecar reads the wrong shared path
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-multi-path"

printf "${C_BOLD}Grading: TS-24: Sidecar reads the wrong shared path${C_RST}\n"
section "Multi-container / volume [ns: ts-multi-path]"

check_r1() {
  field_eq pod pair '{.spec.containers[?(@.name=="reader")].volumeMounts[0].mountPath}' '/data'
}
grade "reader mounts shared at /data" check_r1
check_r2() {
  containers_ready pair 2
}
grade "Pod \`pair\` is Ready (2/2)" check_r2

lab_summary
