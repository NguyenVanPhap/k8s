#!/usr/bin/env bash
# setup.sh - TS-38: Deployment references a missing PVC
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

NS="ts-pvc-deploy"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: TS-38: Deployment references a missing PVC"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"

echo ">> applying lab resources to $NS"
kubectl apply -f - <<'CKAD_LAB_SETUP'
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: state
  namespace: ts-pvc-deploy
spec:
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 128Mi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: keeper
  namespace: ts-pvc-deploy
spec:
  replicas: 1
  selector:
    matchLabels:
      app: keeper
  template:
    metadata:
      labels:
        app: keeper
    spec:
      containers:
      - name: keeper
        image: busybox:1.36
        command: ["sh","-c","echo hi > /data/x; sleep 3600"]
        volumeMounts:
        - name: state
          mountPath: /data
      volumes:
      - name: state
        persistentVolumeClaim:
          claimName: state-pvc
CKAD_LAB_SETUP

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
echo "Something here is broken on purpose - diagnose and fix it."
