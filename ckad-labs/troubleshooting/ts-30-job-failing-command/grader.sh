#!/usr/bin/env bash
# grader.sh - TS-30: Job never completes (command fails)
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-job-fail"

printf "${C_BOLD}Grading: TS-30: Job never completes (command fails)${C_RST}\n"
section "Jobs / command [ns: ts-job-fail]"

check_r1() {
  job_complete migrate
}
grade "Job \`migrate\` reaches Complete" check_r1

lab_summary
