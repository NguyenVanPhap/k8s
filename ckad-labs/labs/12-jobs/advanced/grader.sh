#!/usr/bin/env bash
# grader.sh - Jobs (Advanced): backoffLimit and activeDeadlineSeconds
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-jobs-advanced"

printf "${C_BOLD}Grading: Jobs (Advanced): backoffLimit and activeDeadlineSeconds${C_RST}\n"
section "Jobs [ns: lab-jobs-advanced]"

check_r1() {
  field_eq job bounded '{.spec.backoffLimit}' '2'
}
grade "Job \`bounded\` backoffLimit is 2" check_r1
check_r2() {
  field_eq job bounded '{.spec.activeDeadlineSeconds}' '60'
}
grade "Job \`bounded\` activeDeadlineSeconds is 60" check_r2
check_r3() {
  job_complete bounded
}
grade "Job \`bounded\` reaches Complete" check_r3

lab_summary
