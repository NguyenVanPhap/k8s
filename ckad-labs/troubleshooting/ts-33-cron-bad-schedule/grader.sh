#!/usr/bin/env bash
# grader.sh - TS-33: CronJob has an invalid schedule
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-cron-schedule"

printf "${C_BOLD}Grading: TS-33: CronJob has an invalid schedule${C_RST}\n"
section "CronJobs / schedule [ns: ts-cron-schedule]"

check_r1() {
  field_eq cronjob report '{.spec.schedule}' '*/5 * * * *'
}
grade "CronJob \`report\` schedule is */5 * * * *" check_r1

lab_summary
