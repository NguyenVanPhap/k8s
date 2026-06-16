#!/usr/bin/env bash
# setup.sh - TS-13: Secret volume mounted at the wrong path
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

NS="ts-secret-path"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: TS-13: Secret volume mounted at the wrong path"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"

echo ">> applying lab resources to $NS"
kubectl apply -f - <<'CKAD_LAB_SETUP'
apiVersion: v1
kind: Secret
metadata:
  name: tok
  namespace: ts-secret-path
type: Opaque
stringData:
  token: abc
---
apiVersion: v1
kind: Pod
metadata:
  name: app
  namespace: ts-secret-path
  labels:
    app: app
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh","-c","cat /etc/secret/token && sleep 3600"]
    volumeMounts:
    - name: sec
      mountPath: /etc/wrong
  volumes:
  - name: sec
    secret:
      secretName: tok
CKAD_LAB_SETUP

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
echo "Something here is broken on purpose - diagnose and fix it."
