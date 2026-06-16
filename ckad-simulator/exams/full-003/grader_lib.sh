#!/usr/bin/env bash
# grader_lib.sh - shared helpers for CKAD Simulator graders.
#
# Every check helper operates inside the namespace held in the global $NS,
# which the generated grader.sh sets before each task's requirements.
# Helpers return 0 when the condition holds and non-zero otherwise.

set -u

SCORE=0
MAX_SCORE=0
PASS_COUNT=0
FAIL_COUNT=0

# Retry knobs for time-sensitive checks (readiness, Bound, Complete, ...).
GRADE_ATTEMPTS="${GRADE_ATTEMPTS:-3}"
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

# grade <points> <label> <check-function-name>
# Retries the check a few times so freshly-applied resources can settle.
grade() {
  local points="$1"; local label="$2"; local fn="$3"
  MAX_SCORE=$((MAX_SCORE + points))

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
    SCORE=$((SCORE + points))
    PASS_COUNT=$((PASS_COUNT + 1))
    printf "${C_PASS}[PASS]${C_RST} (%2d/%-2d) %s\n" "$points" "$points" "$label"
  else
    FAIL_COUNT=$((FAIL_COUNT + 1))
    printf "${C_FAIL}[FAIL]${C_RST} (%2d/%-2d) %s\n" 0 "$points" "$label"
  fi
}

summary() {
  local threshold=66
  printf "\n${C_BOLD}========================================${C_RST}\n"
  printf "Requirements passed: %d   failed: %d\n" "$PASS_COUNT" "$FAIL_COUNT"
  printf "${C_BOLD}SCORE: %d/%d${C_RST}\n" "$SCORE" "$MAX_SCORE"
  if [ "$SCORE" -ge "$threshold" ]; then
    printf "${C_PASS}RESULT: PASS (>= %d needed)${C_RST}\n" "$threshold"
  else
    printf "${C_FAIL}RESULT: FAIL (>= %d needed)${C_RST}\n" "$threshold"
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

# deploy_available <name> : declared replicas > 0 and all are ready
deploy_available() {
  local ready desired
  ready="$(jp deployment "$1" '{.status.readyReplicas}')"; ready="${ready:-0}"
  desired="$(jp deployment "$1" '{.spec.replicas}')"; desired="${desired:-0}"
  [ "$desired" -gt 0 ] 2>/dev/null || return 1
  [ "$ready" = "$desired" ]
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
  # Fall back to EndpointSlices on clusters without the legacy Endpoints object.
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
