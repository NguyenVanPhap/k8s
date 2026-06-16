#!/usr/bin/env bash
# grader.sh - TS-08: Pod fails - missing ConfigMap key
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-cm-missing-key"

printf "${C_BOLD}Grading: TS-08: Pod fails - missing ConfigMap key${C_RST}\n"
section "ConfigMap / key [ns: ts-cm-missing-key]"

check_r1() {
  field_eq configmap app-config '{.data.APP_MODE}' 'production'
}
grade "ConfigMap has APP_MODE=production" check_r1
check_r2() {
  field_eq configmap app-config '{.data.LOG_LEVEL}' 'info'
}
grade "ConfigMap keeps LOG_LEVEL=info" check_r2
check_r3() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r3

lab_summary
