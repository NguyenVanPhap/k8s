#!/usr/bin/env bash
# grader.sh - Multi-container (Beginner): Sidecar sharing emptyDir
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-multi-beginner"

printf "${C_BOLD}Grading: Multi-container (Beginner): Sidecar sharing emptyDir${C_RST}\n"
section "Multi-container Pods [ns: lab-multi-beginner]"

check_r1() {
  field_contains pod pair '{.spec.containers[*].name}' 'writer' \
    && field_contains pod pair '{.spec.containers[*].name}' 'reader'
}
grade "Pod \`pair\` has containers writer and reader" check_r1
check_r2() {
  field_eq pod pair '{.spec.containers[?(@.name=="writer")].volumeMounts[0].mountPath}' '/data' \
    && field_eq pod pair '{.spec.containers[?(@.name=="reader")].volumeMounts[0].mountPath}' '/data'
}
grade "Both containers mount shared at /data" check_r2
check_r3() {
  containers_ready pair 2
}
grade "Pod \`pair\` is Ready (2/2)" check_r3

lab_summary
