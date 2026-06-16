#!/usr/bin/env bash
# grader.sh - TS-10: ConfigMap volume mounted at the wrong path
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-cm-mountpath"

printf "${C_BOLD}Grading: TS-10: ConfigMap volume mounted at the wrong path${C_RST}\n"
section "ConfigMap / volume [ns: ts-cm-mountpath]"

check_r1() {
  field_eq pod web '{.spec.containers[0].volumeMounts[0].mountPath}' '/usr/share/nginx/html/index.html'
}
grade "Volume mounts at /usr/share/nginx/html/index.html" check_r1
check_r2() {
  pod_running web
}
grade "Pod \`web\` is Running" check_r2

lab_summary
