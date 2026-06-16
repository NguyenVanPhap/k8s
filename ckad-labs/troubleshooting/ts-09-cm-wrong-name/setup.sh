#!/usr/bin/env bash
# setup.sh - TS-09: Pod references the wrong ConfigMap name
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

NS="ts-cm-wrong-name"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: TS-09: Pod references the wrong ConfigMap name"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"

echo ">> applying lab resources to $NS"
kubectl apply -f - <<'CKAD_LAB_SETUP'
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
  namespace: ts-cm-wrong-name
data:
  GREETING: hi
---
apiVersion: v1
kind: Pod
metadata:
  name: app
  namespace: ts-cm-wrong-name
  labels:
    app: app
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh","-c","echo $GREETING; sleep 3600"]
    env:
    - name: GREETING
      valueFrom:
        configMapKeyRef:
          name: app-cfg
          key: GREETING
CKAD_LAB_SETUP

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
echo "Something here is broken on purpose - diagnose and fix it."
