#!/usr/bin/env bash
# grader.sh - TS-29: Init container image cannot be pulled
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-init-image"

printf "${C_BOLD}Grading: TS-29: Init container image cannot be pulled${C_RST}\n"
section "Init / image [ns: ts-init-image]"

check_r1() {
  field_eq pod app '{.spec.initContainers[0].image}' 'busybox:1.36'
}
grade "Init container uses a valid image" check_r1
check_r2() {
  init_completed app && pod_ready app
}
grade "Init completed and Pod Ready" check_r2

lab_summary
