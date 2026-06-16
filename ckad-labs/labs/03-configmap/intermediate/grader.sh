#!/usr/bin/env bash
# grader.sh - ConfigMap (Intermediate): Load all keys with envFrom
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-cm-intermediate"

printf "${C_BOLD}Grading: ConfigMap (Intermediate): Load all keys with envFrom${C_RST}\n"
section "ConfigMap [ns: lab-cm-intermediate]"

check_r1() {
  field_eq configmap settings '{.data.GREETING}' 'hello' \
    && field_eq configmap settings '{.data.TIER}' 'backend'
}
grade "ConfigMap \`settings\` has GREETING=hello and TIER=backend" check_r1
check_r2() {
  field_eq pod app '{.spec.containers[0].envFrom[0].configMapRef.name}' 'settings'
}
grade "Pod \`app\` uses envFrom configMapRef settings" check_r2
check_r3() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r3

lab_summary
