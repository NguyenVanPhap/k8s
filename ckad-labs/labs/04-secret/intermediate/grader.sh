#!/usr/bin/env bash
# grader.sh - Secret (Intermediate): Load all keys with envFrom
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-secret-intermediate"

printf "${C_BOLD}Grading: Secret (Intermediate): Load all keys with envFrom${C_RST}\n"
section "Secret [ns: lab-secret-intermediate]"

check_r1() {
  field_nonempty secret api-cred '{.data.API_USER}' \
    && field_nonempty secret api-cred '{.data.API_KEY}'
}
grade "Secret \`api-cred\` has API_USER and API_KEY" check_r1
check_r2() {
  field_eq pod app '{.spec.containers[0].envFrom[0].secretRef.name}' 'api-cred'
}
grade "Pod \`app\` uses envFrom secretRef api-cred" check_r2
check_r3() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r3

lab_summary
