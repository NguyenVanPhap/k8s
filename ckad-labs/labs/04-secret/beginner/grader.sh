#!/usr/bin/env bash
# grader.sh - Secret (Beginner): Env var from a Secret
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-secret-beginner"

printf "${C_BOLD}Grading: Secret (Beginner): Env var from a Secret${C_RST}\n"
section "Secret [ns: lab-secret-beginner]"

check_r1() {
  field_nonempty secret db-cred '{.data.DB_PASSWORD}'
}
grade "Secret \`db-cred\` has key DB_PASSWORD" check_r1
check_r2() {
  field_eq pod app '{.spec.containers[0].env[0].valueFrom.secretKeyRef.name}' 'db-cred'
}
grade "Pod \`app\` injects DB_PASSWORD from the Secret" check_r2
check_r3() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r3

lab_summary
