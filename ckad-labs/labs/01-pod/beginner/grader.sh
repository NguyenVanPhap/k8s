#!/usr/bin/env bash
# grader.sh - Pod (Beginner): Run a single Pod
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-pod-beginner"

printf "${C_BOLD}Grading: Pod (Beginner): Run a single Pod${C_RST}\n"
section "Pod [ns: lab-pod-beginner]"

check_r1() {
  res_exists pod web
}
grade "Pod \`web\` exists" check_r1
check_r2() {
  field_eq pod web '{.spec.containers[0].image}' 'nginx:1.27'
}
grade "Pod \`web\` uses image nginx:1.27" check_r2
check_r3() {
  field_eq pod web '{.metadata.labels.app}' 'web'
}
grade "Pod \`web\` has label app=web" check_r3
check_r4() {
  pod_running web
}
grade "Pod \`web\` is Running" check_r4

lab_summary
