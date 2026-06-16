#!/usr/bin/env bash
# grader.sh - Pod (Intermediate): Env vars, labels and resources
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-pod-intermediate"

printf "${C_BOLD}Grading: Pod (Intermediate): Env vars, labels and resources${C_RST}\n"
section "Pod [ns: lab-pod-intermediate]"

check_r1() {
  field_eq pod api '{.spec.containers[0].env[?(@.name=="TIER")].value}' 'backend'
}
grade "Pod \`api\` has env TIER=backend" check_r1
check_r2() {
  field_eq pod api '{.spec.containers[0].env[?(@.name=="REGION")].value}' 'eu'
}
grade "Pod \`api\` has env REGION=eu" check_r2
check_r3() {
  field_eq pod api '{.metadata.labels.app}' 'api' \
    && field_eq pod api '{.metadata.labels.tier}' 'backend'
}
grade "Pod \`api\` has labels app=api and tier=backend" check_r3
check_r4() {
  field_eq pod api '{.spec.containers[0].resources.requests.cpu}' '50m' \
    && field_eq pod api '{.spec.containers[0].resources.requests.memory}' '32Mi'
}
grade "Pod \`api\` requests cpu=50m and memory=32Mi" check_r4
check_r5() {
  pod_running api
}
grade "Pod \`api\` is Running" check_r5

lab_summary
