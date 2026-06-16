#!/usr/bin/env bash
# grader.sh - Readiness Probe (Beginner): HTTP GET readiness
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-readiness-beginner"

printf "${C_BOLD}Grading: Readiness Probe (Beginner): HTTP GET readiness${C_RST}\n"
section "Readiness Probe [ns: lab-readiness-beginner]"

check_r1() {
  probe_set pod web readiness
}
grade "Pod \`web\` has a readiness probe" check_r1
check_r2() {
  field_eq pod web '{.spec.containers[0].readinessProbe.httpGet.path}' '/' \
    && field_eq pod web '{.spec.containers[0].readinessProbe.httpGet.port}' '80'
}
grade "Readiness probe is HTTP GET / on port 80" check_r2
check_r3() {
  pod_ready web
}
grade "Pod \`web\` is Ready" check_r3

lab_summary
