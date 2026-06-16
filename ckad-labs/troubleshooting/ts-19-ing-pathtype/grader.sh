#!/usr/bin/env bash
# grader.sh - TS-19: Ingress has an invalid path/pathType
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-ing-path"

printf "${C_BOLD}Grading: TS-19: Ingress has an invalid path/pathType${C_RST}\n"
section "Ingress / path [ns: ts-ing-path]"

check_r1() {
  field_eq ingress web '{.spec.rules[0].http.paths[0].path}' '/' \
    && field_eq ingress web '{.spec.rules[0].http.paths[0].pathType}' 'Prefix'
}
grade "Ingress path is / with pathType Prefix" check_r1

lab_summary
