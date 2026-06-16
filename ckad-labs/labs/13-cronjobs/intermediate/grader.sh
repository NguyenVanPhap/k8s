#!/usr/bin/env bash
# grader.sh - CronJobs (Intermediate): Concurrency and history limits
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-cron-intermediate"

printf "${C_BOLD}Grading: CronJobs (Intermediate): Concurrency and history limits${C_RST}\n"
section "CronJobs [ns: lab-cron-intermediate]"

check_r1() {
  field_eq cronjob nightly '{.spec.concurrencyPolicy}' 'Forbid'
}
grade "CronJob \`nightly\` concurrencyPolicy is Forbid" check_r1
check_r2() {
  field_eq cronjob nightly '{.spec.successfulJobsHistoryLimit}' '3' \
    && field_eq cronjob nightly '{.spec.failedJobsHistoryLimit}' '1'
}
grade "History limits are 3 (success) and 1 (failed)" check_r2
check_r3() {
  cronjob_exists nightly
}
grade "CronJob \`nightly\` exists" check_r3

lab_summary
