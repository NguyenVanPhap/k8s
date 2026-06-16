#!/usr/bin/env bash
# grader.sh - ConfigMap (Beginner): Single env var from a ConfigMap
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-cm-beginner"

printf "${C_BOLD}Grading: ConfigMap (Beginner): Single env var from a ConfigMap${C_RST}\n"
section "ConfigMap [ns: lab-cm-beginner]"

check_r1() {
  field_eq configmap app-config '{.data.LOG_LEVEL}' 'debug'
}
grade "ConfigMap \`app-config\` has LOG_LEVEL=debug" check_r1
check_r2() {
  field_eq pod app '{.spec.containers[0].env[0].valueFrom.configMapKeyRef.name}' 'app-config'
}
grade "Pod \`app\` injects LOG_LEVEL from the ConfigMap" check_r2
check_r3() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r3

lab_summary
