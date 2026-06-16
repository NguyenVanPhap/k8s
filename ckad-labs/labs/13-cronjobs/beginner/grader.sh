#!/usr/bin/env bash
# grader.sh - CronJobs (Beginner): A scheduled job
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-cron-beginner"

printf "${C_BOLD}Grading: CronJobs (Beginner): A scheduled job${C_RST}\n"
section "CronJobs [ns: lab-cron-beginner]"

check_r1() {
  field_eq cronjob report '{.spec.schedule}' '*/5 * * * *'
}
grade "CronJob \`report\` schedule is */5 * * * *" check_r1
check_r2() {
  field_eq cronjob report '{.spec.jobTemplate.spec.template.spec.restartPolicy}' 'OnFailure'
}
grade "Job template restartPolicy is OnFailure" check_r2
check_r3() {
  cronjob_exists report
}
grade "CronJob \`report\` exists" check_r3

lab_summary
