#!/usr/bin/env bash
# setup.sh - Liveness Probe (Advanced): TCP liveness on a Deployment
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

NS="lab-liveness-advanced"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: Liveness Probe (Advanced): TCP liveness on a Deployment"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
