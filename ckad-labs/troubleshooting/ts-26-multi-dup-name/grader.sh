#!/usr/bin/env bash
# grader.sh - TS-26: Duplicate container names
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-multi-dup"

printf "${C_BOLD}Grading: TS-26: Duplicate container names${C_RST}\n"
section "Multi-container / names [ns: ts-multi-dup]"

check_r1() {
  field_contains pod app '{.spec.containers[*].name}' 'app' \
    && field_contains pod app '{.spec.containers[*].name}' 'sidecar'
}
grade "Pod has containers named app and sidecar" check_r1
check_r2() {
  containers_ready app 2
}
grade "Pod \`app\` is Ready (2/2)" check_r2

lab_summary
