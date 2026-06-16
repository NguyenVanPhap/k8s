#!/usr/bin/env bash
# grader.sh - TS-25: volumeMount references an undefined volume
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-multi-name"

printf "${C_BOLD}Grading: TS-25: volumeMount references an undefined volume${C_RST}\n"
section "Multi-container / volume name [ns: ts-multi-name]"

check_r1() {
  field_eq pod app '{.spec.containers[0].volumeMounts[0].name}' 'data' \
    && field_eq pod app '{.spec.volumes[0].name}' 'data'
}
grade "volumeMount and volume names match (data)" check_r1
check_r2() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r2

lab_summary
