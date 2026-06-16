#!/usr/bin/env bash
# grader.sh - CronJobs (Advanced): Suspend and startingDeadlineSeconds
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-cron-advanced"

printf "${C_BOLD}Grading: CronJobs (Advanced): Suspend and startingDeadlineSeconds${C_RST}\n"
section "CronJobs [ns: lab-cron-advanced]"

check_r1() {
  field_eq cronjob maint '{.spec.suspend}' 'true'
}
grade "CronJob \`maint\` is suspended" check_r1
check_r2() {
  field_eq cronjob maint '{.spec.startingDeadlineSeconds}' '120'
}
grade "startingDeadlineSeconds is 120" check_r2
check_r3() {
  cronjob_exists maint
}
grade "CronJob \`maint\` exists" check_r3

lab_summary
