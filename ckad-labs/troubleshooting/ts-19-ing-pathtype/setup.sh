#!/usr/bin/env bash
# setup.sh - TS-19: Ingress has an invalid path/pathType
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

NS="ts-ing-path"

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up namespace $NS ..."
  kubectl delete namespace "$NS" --ignore-not-found --wait=false
  exit 0
fi

echo "Preparing lab: TS-19: Ingress has an invalid path/pathType"
kubectl get namespace "$NS" >/dev/null 2>&1 || kubectl create namespace "$NS"

echo ">> applying lab resources to $NS"
kubectl apply -f - <<'CKAD_LAB_SETUP'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  namespace: ts-ing-path
spec:
  replicas: 1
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
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: web
  namespace: ts-ing-path
spec:
  selector:
    app: web
  ports:
  - port: 80
    targetPort: 80
CKAD_LAB_SETUP
kubectl apply -f - <<'CKAD_BROKEN' || true
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: web
  namespace: ts-ing-path
spec:
  rules:
  - host: web.local
    http:
      paths:
      - path: app
        pathType: Prefix
        backend:
          service:
            name: web
            port:
              number: 80
CKAD_BROKEN

echo
echo "Ready. Read task.md, then solve in namespace: $NS"
echo "Something here is broken on purpose - diagnose and fix it."
