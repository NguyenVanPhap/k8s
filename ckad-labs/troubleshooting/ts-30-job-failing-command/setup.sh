#!/usr/bin/env bash
# setup.sh - TS-30: Job never completes (command fails)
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

NS="ts-job-fail"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: TS-30: Job never completes (command fails)"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"

echo ">> applying lab resources to $NS"
kubectl apply -f - <<'CKAD_LAB_SETUP'
apiVersion: batch/v1
kind: Job
metadata:
  name: migrate
  namespace: ts-job-fail
spec:
  backoffLimit: 1
  template:
    spec:
      restartPolicy: Never
      containers:
      - name: migrate
        image: busybox:1.36
        command: ["sh","-c","exit 1"]
CKAD_LAB_SETUP

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
echo "Something here is broken on purpose - diagnose and fix it."
