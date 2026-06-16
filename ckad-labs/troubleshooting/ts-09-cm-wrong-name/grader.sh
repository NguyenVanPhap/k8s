#!/usr/bin/env bash
# grader.sh - TS-09: Pod references the wrong ConfigMap name
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-cm-wrong-name"

printf "${C_BOLD}Grading: TS-09: Pod references the wrong ConfigMap name${C_RST}\n"
section "ConfigMap / reference [ns: ts-cm-wrong-name]"

check_r1() {
  field_eq pod app '{.spec.containers[0].env[0].valueFrom.configMapKeyRef.name}' 'app-config'
}
grade "Pod references ConfigMap app-config" check_r1
check_r2() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r2

lab_summary
