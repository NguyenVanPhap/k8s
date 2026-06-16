#!/usr/bin/env bash
# grader.sh - TS-21: Readiness probe wrong path keeps Pod out of Service
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-probe-readiness"

printf "${C_BOLD}Grading: TS-21: Readiness probe wrong path keeps Pod out of Service${C_RST}\n"
section "Probes / readiness [ns: ts-probe-readiness]"

check_r1() {
  field_eq deployment web '{.spec.template.spec.containers[0].readinessProbe.httpGet.path}' '/'
}
grade "Readiness path is /" check_r1
check_r2() {
  endpoints_present web
}
grade "Service \`web\` has at least one endpoint" check_r2

lab_summary
