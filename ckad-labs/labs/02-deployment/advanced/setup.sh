#!/usr/bin/env bash
# setup.sh - Deployment (Advanced): Rollout undo and update strategy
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

NS="lab-deploy-advanced"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: Deployment (Advanced): Rollout undo and update strategy"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"

echo ">> applying lab resources to $NS"
kubectl apply -f - <<'CKAD_LAB_SETUP'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: lab-deploy-advanced
  labels:
    app: web
  annotations:
    kubernetes.io/change-cause: "good image"
spec:
  replicas: 2
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: web
        image: nginx:1.27
CKAD_LAB_SETUP
kubectl -n lab-deploy-advanced rollout status deployment/web --timeout=90s || true
kubectl -n lab-deploy-advanced set image deployment/web web=nginx:does-not-exist
sleep 3

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
