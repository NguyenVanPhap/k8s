#!/usr/bin/env bash
# grader.sh - TS-35: CronJob jobTemplate has invalid restartPolicy
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-cron-restart"

printf "${C_BOLD}Grading: TS-35: CronJob jobTemplate has invalid restartPolicy${C_RST}\n"
section "CronJobs / template [ns: ts-cron-restart]"

check_r1() {
  rp="$(jp cronjob cleanup '{.spec.jobTemplate.spec.template.spec.restartPolicy}')"
  [ "$rp" = "OnFailure" ] || [ "$rp" = "Never" ]
}
grade "jobTemplate restartPolicy is OnFailure or Never" check_r1
check_r2() {
  cronjob_exists cleanup
}
grade "CronJob \`cleanup\` exists" check_r2

lab_summary
