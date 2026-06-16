#!/usr/bin/env bash
# grader_lib.sh - shared helpers for CKAD Skill Lab graders.
#
# Each lab's grader.sh sets the global $NS to the lab namespace, then calls
# grade() once per requirement and lab_summary() at the end. Check helpers
# return 0 when satisfied and non-zero otherwise. A lab PASSES only when every
# requirement passes.

set -u

PASS_COUNT=0
FAIL_COUNT=0

# Retry knobs so freshly-applied resources have time to settle.
GRADE_ATTEMPTS="${GRADE_ATTEMPTS:-4}"
GRADE_SLEEP="${GRADE_SLEEP:-3}"

if [ -t 1 ]; then
  C_PASS="\033[0;32m"; C_FAIL="\033[0;31m"; C_DIM="\033[0;90m"; C_BOLD="\033[1m"; C_RST="\033[0m"
else
  C_PASS=""; C_FAIL=""; C_DIM=""; C_BOLD=""; C_RST=""
fi

require_kubectl() {
  if ! command -v kubectl >/dev/null 2>&1; then
    echo "ERROR: kubectl not found in PATH" >&2
    exit 2
  fi
  if ! kubectl cluster-info >/dev/null 2>&1; then
    echo "ERROR: cannot reach a Kubernetes cluster (check your kubeconfig/context)" >&2
    exit 2
  fi
}

section() {
  printf "\n${C_DIM}== %s ==${C_RST}\n" "$1"
}

# grade <label> <check-function-name>
# Retries the check a few times before declaring failure.
grade() {
  local label="$1"; local fn="$2"
  local attempt=1 ok=1
  while [ "$attempt" -le "$GRADE_ATTEMPTS" ]; do
    if "$fn" >/dev/null 2>&1; then
      ok=0
      break
    fi
    attempt=$((attempt + 1))
    [ "$attempt" -le "$GRADE_ATTEMPTS" ] && sleep "$GRADE_SLEEP"
  done

  if [ "$ok" -eq 0 ]; then
    PASS_COUNT=$((PASS_COUNT + 1))
    printf "${C_PASS}[PASS]${C_RST} %s\n" "$label"
  else
    FAIL_COUNT=$((FAIL_COUNT + 1))
    printf "${C_FAIL}[FAIL]${C_RST} %s\n" "$label"
  fi
}

# lab_summary : a lab passes only if all requirements passed.
lab_summary() {
  local total=$((PASS_COUNT + FAIL_COUNT))
  printf "\n${C_BOLD}----------------------------------------${C_RST}\n"
  printf "Requirements: %d passed, %d failed (of %d)\n" "$PASS_COUNT" "$FAIL_COUNT" "$total"
  if [ "$FAIL_COUNT" -eq 0 ] && [ "$total" -gt 0 ]; then
    printf "${C_PASS}${C_BOLD}LAB RESULT: PASS${C_RST}\n"
    exit 0
  else
    printf "${C_FAIL}${C_BOLD}LAB RESULT: FAIL${C_RST}\n"
    printf "${C_DIM}Review the failed requirements above, then re-run: bash grader.sh${C_RST}\n"
    exit 1
  fi
}

# ---------------------------------------------------------------------------
# Field helpers (all scoped to $NS)
# ---------------------------------------------------------------------------

# jp <kind> <name> <jsonpath>
jp() {
  kubectl -n "$NS" get "$1" "$2" -o jsonpath="$3" 2>/dev/null
}

# res_exists <kind> <name>
res_exists() {
  kubectl -n "$NS" get "$1" "$2" >/dev/null 2>&1
}

# field_eq <kind> <name> <jsonpath> <expected>
field_eq() {
  local got
  got="$(jp "$1" "$2" "$3")"
  [ "$got" = "$4" ]
}

# field_contains <kind> <name> <jsonpath> <needle>
field_contains() {
  local got
  got="$(jp "$1" "$2" "$3")"
  case "$got" in
    *"$4"*) return 0 ;;
    *) return 1 ;;
  esac
}

# field_nonempty <kind> <name> <jsonpath>
field_nonempty() {
  local got
  got="$(jp "$1" "$2" "$3")"
  [ -n "$got" ]
}

# field_gte <kind> <name> <jsonpath> <min> : numeric field >= min
field_gte() {
  local got
  got="$(jp "$1" "$2" "$3")"
  [ -n "$got" ] || return 1
  [ "$got" -ge "$4" ] 2>/dev/null
}

# deploy_available <name> : declared replicas > 0 and all are ready
deploy_available() {
  local ready desired
  ready="$(jp deployment "$1" '{.status.readyReplicas}')"; ready="${ready:-0}"
  desired="$(jp deployment "$1" '{.spec.replicas}')"; desired="${desired:-0}"
  [ "$desired" -gt 0 ] 2>/dev/null || return 1
  [ "$ready" = "$desired" ]
}

# pod_running <name> : Pod phase is Running
pod_running() {
  field_eq pod "$1" '{.status.phase}' 'Running'
}

# pods_ready_by_label <selector> : >=1 pod and every match is Ready=True
pods_ready_by_label() {
  local out
  out="$(kubectl -n "$NS" get pods -l "$1" \
    -o jsonpath='{range .items[*]}{.status.conditions[?(@.type=="Ready")].status}{"\n"}{end}' 2>/dev/null)"
  [ -n "$out" ] || return 1
  if printf '%s\n' "$out" | grep -vq '^True$'; then
    return 1
  fi
  return 0
}

# pod_ready <name> : a single named Pod is Ready=True
pod_ready() {
  local s
  s="$(jp pod "$1" '{.status.conditions[?(@.type=="Ready")].status}')"
  [ "$s" = "True" ]
}

# restarts_zero <selector> : >=1 pod and all container restartCounts are 0
restarts_zero() {
  local out
  out="$(kubectl -n "$NS" get pods -l "$1" \
    -o jsonpath='{range .items[*]}{.status.containerStatuses[*].restartCount}{"\n"}{end}' 2>/dev/null)"
  [ -n "$out" ] || return 1
  if printf '%s\n' "$out" | tr ' ' '\n' | grep -vqe '^0$' -e '^$'; then
    return 1
  fi
  return 0
}

# containers_ready <pod> <expected-count> : at least N containers report ready
containers_ready() {
  local readies n
  readies="$(jp pod "$1" '{.status.containerStatuses[*].ready}')"
  n="$(printf '%s' "$readies" | tr ' ' '\n' | grep -c '^true$')"
  [ "${n:-0}" -ge "$2" ] 2>/dev/null
}

# endpoints_present <service> : the Service has >=1 backing endpoint IP
endpoints_present() {
  local ips slice
  ips="$(kubectl -n "$NS" get endpoints "$1" -o jsonpath='{.subsets[*].addresses[*].ip}' 2>/dev/null)"
  if [ -n "$ips" ]; then
    return 0
  fi
  slice="$(kubectl -n "$NS" get endpointslices -l "kubernetes.io/service-name=$1" \
    -o jsonpath='{.items[*].endpoints[*].addresses[*]}' 2>/dev/null)"
  [ -n "$slice" ]
}

# job_complete <name> : Job reports condition Complete=True
job_complete() {
  local s
  s="$(jp job "$1" '{.status.conditions[?(@.type=="Complete")].status}')"
  [ "$s" = "True" ]
}

# probe_set <kind> <name> <readiness|liveness|startup> : probe stanza present
# on the first container of the given workload kind.
probe_set() {
  local kind="$1" name="$2" probe="$3"
  case "$kind" in
    pod) field_nonempty pod "$name" "{.spec.containers[0].${probe}Probe}" ;;
    *)   field_nonempty "$kind" "$name" "{.spec.template.spec.containers[0].${probe}Probe}" ;;
  esac
}

# init_completed <pod> : pod has >=1 initContainer and all terminated exit 0
init_completed() {
  local codes
  codes="$(jp pod "$1" '{.status.initContainerStatuses[*].state.terminated.exitCode}')"
  [ -n "$codes" ] || return 1
  if printf '%s' "$codes" | tr ' ' '\n' | grep -vqe '^0$' -e '^$'; then
    return 1
  fi
  return 0
}

# pvc_bound <name> : PersistentVolumeClaim phase is Bound
pvc_bound() {
  field_eq pvc "$1" '{.status.phase}' 'Bound'
}

# cronjob_exists <name> : CronJob present (schedule readable)
cronjob_exists() {
  field_nonempty cronjob "$1" '{.spec.schedule}'
}
