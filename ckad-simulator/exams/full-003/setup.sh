#!/usr/bin/env bash
# setup.sh - CKAD Simulator exam full-003
# Auto-generated. Deploys broken / scaffold resources for the exam.
#
# Usage:
#   bash setup.sh           deploy the exam environment
#   bash setup.sh --clean   delete every namespace this exam uses
set -euo pipefail

if ! command -v kubectl >/dev/null 2>&1; then
  echo "ERROR: kubectl not found in PATH" >&2
  exit 2
fi
if ! kubectl cluster-info >/dev/null 2>&1; then
  echo "ERROR: cannot reach a Kubernetes cluster (check your kubeconfig/context)" >&2
  exit 2
fi

NAMESPACES=(
  "ckad-full-003-q01"
  "ckad-full-003-q02"
  "ckad-full-003-q03"
  "ckad-full-003-q04"
  "ckad-full-003-q05"
  "ckad-full-003-q06"
  "ckad-full-003-q07"
  "ckad-full-003-q08"
  "ckad-full-003-q09"
  "ckad-full-003-q10"
  "ckad-full-003-q11"
  "ckad-full-003-q12"
  "ckad-full-003-q13"
  "ckad-full-003-q14"
  "ckad-full-003-q15"
)

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up exam full-003 ..."
  for ns in "${NAMESPACES[@]}"; do
    kubectl delete namespace "$ns" --ignore-not-found --wait=false
  done
  echo "Cleanup requested for ${#NAMESPACES[@]} namespace(s)."
  exit 0
fi

echo "Preparing exam full-003 (15 tasks) ..."

for ns in "${NAMESPACES[@]}"; do
  kubectl get namespace "$ns" >/dev/null 2>&1 || kubectl create namespace "$ns"
done

echo ">> q02 (Ingress): applying setup to ckad-full-003-q02"
kubectl apply -f - <<'CKAD_SETUP_q02'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: billing
  namespace: ckad-full-003-q02
spec:
  replicas: 1
  selector:
    matchLabels:
      app: billing
  template:
    metadata:
      labels:
        app: billing
    spec:
      containers:
      - name: web
        image: httpd:2.4
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: billing-svc
  namespace: ckad-full-003-q02
spec:
  selector:
    app: billing
  ports:
  - port: 80
    targetPort: 80

CKAD_SETUP_q02

echo ">> q03 (Secret): applying setup to ckad-full-003-q03"
kubectl apply -f - <<'CKAD_SETUP_q03'
apiVersion: v1
kind: Secret
metadata:
  name: payments-db
  namespace: ckad-full-003-q03
type: Opaque
stringData:
  DB_PASSWORD: s3cr3t-pw
---
apiVersion: v1
kind: Pod
metadata:
  name: payments
  namespace: ckad-full-003-q03
  labels:
    app: payments
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh", "-c", "test -n \"$DB_PASSWORD\" && sleep 3600"]
    env:
    - name: DB_PASSWORD
      valueFrom:
        secretKeyRef:
          name: payments-db
          key: DATABASE_PASSWORD

CKAD_SETUP_q03

echo ">> q04 (Deployment): applying setup to ckad-full-003-q04"
kubectl apply -f - <<'CKAD_SETUP_q04'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: gateway
  namespace: ckad-full-003-q04
  labels:
    app: gateway
spec:
  replicas: 3
  selector:
    matchLabels:
      app: gateway
  template:
    metadata:
      labels:
        app: gateway
    spec:
      containers:
      - name: web
        image: httpd:1.99.9-nope
        ports:
        - containerPort: 80

CKAD_SETUP_q04

echo ">> q05 (Jobs): applying setup to ckad-full-003-q05"
kubectl apply -f - <<'CKAD_SETUP_q05'
apiVersion: batch/v1
kind: Job
metadata:
  name: ledger-migrate
  namespace: ckad-full-003-q05
spec:
  backoffLimit: 2
  template:
    metadata:
      labels:
        job: ledger-migrate
    spec:
      restartPolicy: Never
      containers:
      - name: migrate
        image: busybox:1.36
        command: ["sh", "-c", "exit 1"]

CKAD_SETUP_q05

echo ">> q06 (Service): applying setup to ckad-full-003-q06"
kubectl apply -f - <<'CKAD_SETUP_q06'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: shipping
  namespace: ckad-full-003-q06
spec:
  replicas: 2
  selector:
    matchLabels:
      app: shipping
  template:
    metadata:
      labels:
        app: shipping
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
  name: shipping-svc
  namespace: ckad-full-003-q06
spec:
  selector:
    app: shipping-old
  ports:
  - port: 80
    targetPort: 8080

CKAD_SETUP_q06

echo ">> q08 (Service): applying setup to ckad-full-003-q08"
kubectl apply -f - <<'CKAD_SETUP_q08'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: billing
  namespace: ckad-full-003-q08
spec:
  replicas: 2
  selector:
    matchLabels:
      app: billing
  template:
    metadata:
      labels:
        app: billing
    spec:
      containers:
      - name: web
        image: nginx:1.27
        ports:
        - containerPort: 80

CKAD_SETUP_q08

echo ">> q09 (CronJobs): applying setup to ckad-full-003-q09"
kubectl apply -f - <<'CKAD_SETUP_q09'
apiVersion: batch/v1
kind: CronJob
metadata:
  name: ledger-report
  namespace: ckad-full-003-q09
spec:
  schedule: "*/5 * * *"
  suspend: true
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: Never
          containers:
          - name: report
            image: busybox:1.36
            command: ["sh", "-c", "echo report generated"]

CKAD_SETUP_q09

echo ">> q10 (Multi-container Pods): applying setup to ckad-full-003-q10"
kubectl apply -f - <<'CKAD_SETUP_q10'
apiVersion: v1
kind: Pod
metadata:
  name: reporting
  namespace: ckad-full-003-q10
  labels:
    app: reporting
spec:
  containers:
  - name: writer
    image: busybox:1.36
    command: ["sh", "-c", "echo hello > /data/message.txt; sleep 3600"]
    volumeMounts:
    - name: shared
      mountPath: /data
  - name: reader
    image: busybox:1.36
    command: ["sh", "-c", "until cat /data/message.txt; do sleep 2; done; sleep 3600"]
    volumeMounts:
    - name: shared
      mountPath: /wrong
  volumes:
  - name: shared
    emptyDir: {}

CKAD_SETUP_q10

echo ">> q11 (Probes): applying setup to ckad-full-003-q11"
kubectl apply -f - <<'CKAD_SETUP_q11'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: inventory
  namespace: ckad-full-003-q11
spec:
  replicas: 1
  selector:
    matchLabels:
      app: inventory
  template:
    metadata:
      labels:
        app: inventory
    spec:
      containers:
      - name: web
        image: httpd:2.4
        ports:
        - containerPort: 80
        livenessProbe:
          httpGet:
            path: /healthz-does-not-exist
            port: 80
          initialDelaySeconds: 0
          periodSeconds: 2
          failureThreshold: 1

CKAD_SETUP_q11

echo ">> q12 (PVC): applying setup to ckad-full-003-q12"
kubectl apply -f - <<'CKAD_SETUP_q12'
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: orders-data
  namespace: ckad-full-003-q12
spec:
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 128Mi
---
apiVersion: v1
kind: Pod
metadata:
  name: orders
  namespace: ckad-full-003-q12
  labels:
    app: orders
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh", "-c", "echo data > /data/out.txt; sleep 3600"]
    volumeMounts:
    - name: data
      mountPath: /data
  volumes:
  - name: data
    persistentVolumeClaim:
      claimName: orders-storage

CKAD_SETUP_q12

echo ">> q13 (ConfigMap): applying setup to ckad-full-003-q13"
kubectl apply -f - <<'CKAD_SETUP_q13'
apiVersion: v1
kind: ConfigMap
metadata:
  name: search-config
  namespace: ckad-full-003-q13
data:
  LOG_LEVEL: info
---
apiVersion: v1
kind: Pod
metadata:
  name: search
  namespace: ckad-full-003-q13
  labels:
    app: search
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh", "-c", "echo mode=$APP_MODE; sleep 3600"]
    env:
    - name: APP_MODE
      valueFrom:
        configMapKeyRef:
          name: search-config
          key: APP_MODE

CKAD_SETUP_q13

echo ">> q15 (Ingress): applying setup to ckad-full-003-q15"
kubectl apply -f - <<'CKAD_SETUP_q15'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: gateway
  namespace: ckad-full-003-q15
spec:
  replicas: 1
  selector:
    matchLabels:
      app: gateway
  template:
    metadata:
      labels:
        app: gateway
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
  name: gateway-svc
  namespace: ckad-full-003-q15
spec:
  selector:
    app: gateway
  ports:
  - port: 80
    targetPort: 80
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: gateway-ing
  namespace: ckad-full-003-q15
spec:
  rules:
  - host: gateway.local
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: gateway-missing
            port:
              number: 9090

CKAD_SETUP_q15

echo
echo "Setup complete for exam full-003."
echo "Read task.md, solve the tasks, then run: bash grader.sh"
