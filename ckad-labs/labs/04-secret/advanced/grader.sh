#!/usr/bin/env bash
# grader.sh - Secret (Advanced): Mount a Secret as a read-only volume
# Auto-stamped from labdefs. Scores the lab PASS/FAIL.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl
NS="lab-secret-advanced"

printf "${C_BOLD}Grading: Secret (Advanced): Mount a Secret as a read-only volume${C_RST}\n"
section "Secret [ns: lab-secret-advanced]"

check_r1() {
  field_nonempty secret tls-meta '{.data.token}'
}
grade "Secret \`tls-meta\` has key token" check_r1
check_r2() {
  field_eq pod app '{.spec.volumes[0].secret.secretName}' 'tls-meta'
}
grade "Pod \`app\` volume is backed by Secret tls-meta" check_r2
check_r3() {
  field_eq pod app '{.spec.containers[0].volumeMounts[0].mountPath}' '/etc/secret' \
    && field_eq pod app '{.spec.containers[0].volumeMounts[0].readOnly}' 'true'
}
grade "Secret volume mounted read-only at /etc/secret" check_r3
check_r4() {
  pod_running app
}
grade "Pod \`app\` is Running" check_r4

lab_summary
