#!/usr/bin/env bash
# grader.sh - Startup Probe (Beginner): HTTP startup probe
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-startup-beginner"

printf "${C_BOLD}Grading: Startup Probe (Beginner): HTTP startup probe${C_RST}\n"
section "Startup Probe [ns: lab-startup-beginner]"

check_r1() {
  probe_set pod web startup
}
grade "Pod \`web\` has a startup probe" check_r1
check_r2() {
  field_eq pod web '{.spec.containers[0].startupProbe.httpGet.path}' '/' \
    && field_eq pod web '{.spec.containers[0].startupProbe.failureThreshold}' '30'
}
grade "Startup probe is HTTP GET / on port 80 with failureThreshold 30" check_r2
check_r3() {
  pod_ready web
}
grade "Pod \`web\` is Ready" check_r3

lab_summary
