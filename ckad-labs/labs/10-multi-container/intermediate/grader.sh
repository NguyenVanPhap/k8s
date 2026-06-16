#!/usr/bin/env bash
# grader.sh - Multi-container (Intermediate): Log sidecar
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-multi-intermediate"

printf "${C_BOLD}Grading: Multi-container (Intermediate): Log sidecar${C_RST}\n"
section "Multi-container Pods [ns: lab-multi-intermediate]"

check_r1() {
  field_contains pod web '{.spec.containers[*].name}' 'app' \
    && field_contains pod web '{.spec.containers[*].name}' 'shipper'
}
grade "Pod \`web\` has containers app and shipper" check_r1
check_r2() {
  field_eq pod web '{.spec.containers[?(@.name=="app")].volumeMounts[?(@.name=="logs")].mountPath}' '/var/log/app' \
    && field_eq pod web '{.spec.containers[?(@.name=="shipper")].volumeMounts[?(@.name=="logs")].mountPath}' '/var/log/app'
}
grade "Both containers mount logs at /var/log/app" check_r2
check_r3() {
  containers_ready web 2
}
grade "Pod \`web\` is Ready (2/2)" check_r3

lab_summary
