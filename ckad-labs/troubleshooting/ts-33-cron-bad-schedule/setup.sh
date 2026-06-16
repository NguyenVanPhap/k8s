#!/usr/bin/env bash
# setup.sh - TS-33: CronJob has an invalid schedule
# Auto-stamped from labdefs. Prepares the lab namespace.
#   bash setup.sh           prepare the lab
#   bash setup.sh --clean   remove the lab namespace
set -euo pipefail

if ! command -v kubectl >/dev/null 2>&1; then
  echo "ERROR: kubectl not found in PATH" >&2; exit 2
fi
if ! kubectl cluster-info >/dev/null 2>&1; then
  echo "ERROR: cannot reach a Kubernetes cluster" >&2; exit 2
fi

NS="ts-cron-schedule"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: TS-33: CronJob has an invalid schedule"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"
kubectl apply -f - <<'CKAD_BROKEN' || true
apiVersion: batch/v1
kind: CronJob
metadata:
  name: report
  namespace: ts-cron-schedule
spec:
  schedule: "*/5 * * *"
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
          - name: report
            image: busybox:1.36
            command: ["sh","-c","echo report"]
CKAD_BROKEN

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
echo "Something here is broken on purpose - diagnose and fix it."
