#!/usr/bin/env bash
# grader.sh - Liveness Probe (Beginner): HTTP liveness
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-liveness-beginner"

printf "${C_BOLD}Grading: Liveness Probe (Beginner): HTTP liveness${C_RST}\n"
section "Liveness Probe [ns: lab-liveness-beginner]"

check_r1() {
  probe_set pod web liveness
}
grade "Pod \`web\` has a liveness probe" check_r1
check_r2() {
  field_eq pod web '{.spec.containers[0].livenessProbe.httpGet.path}' '/' \
    && field_eq pod web '{.spec.containers[0].livenessProbe.httpGet.port}' '80'
}
grade "Liveness probe is HTTP GET / on port 80" check_r2
check_r3() {
  pod_running web && restarts_zero 'app=web'
}
grade "Pod \`web\` is Running with 0 restarts" check_r3

lab_summary
