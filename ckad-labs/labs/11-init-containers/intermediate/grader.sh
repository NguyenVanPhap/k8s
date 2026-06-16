#!/usr/bin/env bash
# grader.sh - Init Containers (Intermediate): Init writes a shared file
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-init-intermediate"

printf "${C_BOLD}Grading: Init Containers (Intermediate): Init writes a shared file${C_RST}\n"
section "Init Containers [ns: lab-init-intermediate]"

check_r1() {
  field_eq pod web '{.spec.initContainers[?(@.name=="seed")].volumeMounts[0].mountPath}' '/work'
}
grade "Init container \`seed\` mounts content at /work" check_r1
check_r2() {
  field_eq pod web '{.spec.containers[?(@.name=="web")].volumeMounts[0].mountPath}' '/work'
}
grade "Main container \`web\` mounts content at /work" check_r2
check_r3() {
  init_completed web && pod_ready web
}
grade "Init completed and Pod is Ready" check_r3

lab_summary
