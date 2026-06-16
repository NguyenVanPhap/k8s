#!/usr/bin/env bash
# grader.sh - TS-31: Job rejected (invalid restartPolicy)
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-job-restart"

printf "${C_BOLD}Grading: TS-31: Job rejected (invalid restartPolicy)${C_RST}\n"
section "Jobs / restartPolicy [ns: ts-job-restart]"

check_r1() {
  rp="$(jp job once '{.spec.template.spec.restartPolicy}')"
  [ "$rp" = "Never" ] || [ "$rp" = "OnFailure" ]
}
grade "Job pod template restartPolicy is Never or OnFailure" check_r1
check_r2() {
  job_complete once
}
grade "Job \`once\` reaches Complete" check_r2

lab_summary
