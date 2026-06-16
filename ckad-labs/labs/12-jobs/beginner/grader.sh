#!/usr/bin/env bash
# grader.sh - Jobs (Beginner): A single-completion Job
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-jobs-beginner"

printf "${C_BOLD}Grading: Jobs (Beginner): A single-completion Job${C_RST}\n"
section "Jobs [ns: lab-jobs-beginner]"

check_r1() {
  field_eq job hello '{.spec.template.spec.restartPolicy}' 'Never'
}
grade "Job \`hello\` restartPolicy is Never" check_r1
check_r2() {
  job_complete hello
}
grade "Job \`hello\` reaches Complete" check_r2

lab_summary
