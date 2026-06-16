#!/usr/bin/env bash
# grader.sh - ConfigMap (Advanced): Mount as a volume with subPath
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-cm-advanced"

printf "${C_BOLD}Grading: ConfigMap (Advanced): Mount as a volume with subPath${C_RST}\n"
section "ConfigMap [ns: lab-cm-advanced]"

check_r1() {
  field_contains configmap web-content '{.data.index\.html}' 'Hello CKAD'
}
grade "ConfigMap \`web-content\` has key index.html" check_r1
check_r2() {
  field_eq pod web '{.spec.volumes[0].configMap.name}' 'web-content'
}
grade "Pod \`web\` mounts a volume backed by ConfigMap web-content" check_r2
check_r3() {
  field_contains pod web '{.spec.containers[0].volumeMounts[0].mountPath}' '/usr/share/web'
}
grade "Volume mounts under /usr/share/web" check_r3
check_r4() {
  pod_running web
}
grade "Pod \`web\` is Running" check_r4

lab_summary
