#!/usr/bin/env bash
# grader.sh - TS-32: Job never finishes (long-running command)
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-job-running"

printf "${C_BOLD}Grading: TS-32: Job never finishes (long-running command)${C_RST}\n"
section "Jobs / completion [ns: ts-job-running]"

check_r1() {
  job_complete batch
}
grade "Job \`batch\` reaches Complete" check_r1

lab_summary
