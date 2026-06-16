#!/usr/bin/env bash
# grader.sh - TS-11: Pod references a non-existent Secret key
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-secret-key"

printf "${C_BOLD}Grading: TS-11: Pod references a non-existent Secret key${C_RST}\n"
section "Secret / key [ns: ts-secret-key]"

check_r1() {
  field_eq pod app '{.spec.containers[0].env[0].valueFrom.secretKeyRef.key}' 'DB_PASSWORD'
}
grade "secretKeyRef key is DB_PASSWORD" check_r1
check_r2() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r2

lab_summary
