#!/usr/bin/env bash
# setup.sh - TS-28: Init writes to a path the app can't see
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

NS="ts-init-volume"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: TS-28: Init writes to a path the app can't see"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"

echo ">> applying lab resources to $NS"
kubectl apply -f - <<'CKAD_LAB_SETUP'
apiVersion: v1
kind: Pod
metadata:
  name: web
  namespace: ts-init-volume
  labels:
    app: web
spec:
  initContainers:
  - name: seed
    image: busybox:1.36
    command: ["sh","-c","echo hi > /work/index.html"]
    volumeMounts:
    - name: content
      mountPath: /data
  containers:
  - name: web
    image: busybox:1.36
    command: ["sh","-c","cat /work/index.html && sleep 3600"]
    volumeMounts:
    - name: content
      mountPath: /work
  volumes:
  - name: content
    emptyDir: {}
CKAD_LAB_SETUP

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
echo "Something here is broken on purpose - diagnose and fix it."
