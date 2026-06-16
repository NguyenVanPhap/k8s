#!/usr/bin/env bash
# grader.sh - Multi-container (Advanced): Ambassador + resource splits
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-multi-advanced"

printf "${C_BOLD}Grading: Multi-container (Advanced): Ambassador + resource splits${C_RST}\n"
section "Multi-container Pods [ns: lab-multi-advanced]"

check_r1() {
  field_eq pod proxyapp '{.spec.containers[?(@.name=="app")].resources.requests.cpu}' '50m' \
    && field_eq pod proxyapp '{.spec.containers[?(@.name=="app")].resources.requests.memory}' '32Mi'
}
grade "Container \`app\` requests cpu=50m, memory=32Mi" check_r1
check_r2() {
  field_eq pod proxyapp '{.spec.containers[?(@.name=="proxy")].resources.requests.cpu}' '25m' \
    && field_eq pod proxyapp '{.spec.containers[?(@.name=="proxy")].resources.requests.memory}' '16Mi'
}
grade "Container \`proxy\` requests cpu=25m, memory=16Mi" check_r2
check_r3() {
  containers_ready proxyapp 2
}
grade "Pod \`proxyapp\` is Ready (2/2)" check_r3

lab_summary
