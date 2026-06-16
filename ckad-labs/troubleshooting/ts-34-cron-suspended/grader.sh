#!/usr/bin/env bash
# grader.sh - TS-34: CronJob is suspended
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-cron-suspend"

printf "${C_BOLD}Grading: TS-34: CronJob is suspended${C_RST}\n"
section "CronJobs / suspend [ns: ts-cron-suspend]"

check_r1() {
  field_eq cronjob nightly '{.spec.suspend}' 'false'
}
grade "CronJob \`nightly\` is not suspended" check_r1

lab_summary
