#!/usr/bin/env bash
# grader.sh - Jobs (Intermediate): Parallelism and completions
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-jobs-intermediate"

printf "${C_BOLD}Grading: Jobs (Intermediate): Parallelism and completions${C_RST}\n"
section "Jobs [ns: lab-jobs-intermediate]"

check_r1() {
  field_eq job batch '{.spec.completions}' '6' \
    && field_eq job batch '{.spec.parallelism}' '3'
}
grade "Job \`batch\` has completions=6 and parallelism=3" check_r1
check_r2() {
  job_complete batch
}
grade "Job \`batch\` reaches Complete" check_r2

lab_summary
