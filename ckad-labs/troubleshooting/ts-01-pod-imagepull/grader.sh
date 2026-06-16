#!/usr/bin/env bash
# grader.sh - TS-01: Pod stuck in ImagePullBackOff
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-pod-imagepull"

printf "${C_BOLD}Grading: TS-01: Pod stuck in ImagePullBackOff${C_RST}\n"
section "Pod / image [ns: ts-pod-imagepull]"

check_r1() {
  field_eq pod web '{.spec.containers[0].image}' 'nginx:1.27'
}
grade "Pod \`web\` uses a valid pullable image" check_r1
check_r2() {
  pod_running web
}
grade "Pod \`web\` is Running" check_r2

lab_summary
