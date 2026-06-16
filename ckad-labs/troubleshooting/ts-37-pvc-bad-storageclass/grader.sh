#!/usr/bin/env bash
# grader.sh - TS-37: PVC stays Pending (bad storageClassName)
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="ts-pvc-sc"

printf "${C_BOLD}Grading: TS-37: PVC stays Pending (bad storageClassName)${C_RST}\n"
section "PVC / storageClass [ns: ts-pvc-sc]"

check_r1() {
  pvc_bound data
}
grade "PVC \`data\` is Bound" check_r1

lab_summary
