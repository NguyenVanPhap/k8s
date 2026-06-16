#!/usr/bin/env bash
# setup.sh - CKAD Simulator exam full-002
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
  "ckad-full-002-q01"
  "ckad-full-002-q02"
  "ckad-full-002-q03"
  "ckad-full-002-q04"
  "ckad-full-002-q05"
  "ckad-full-002-q06"
  "ckad-full-002-q07"
  "ckad-full-002-q08"
  "ckad-full-002-q09"
  "ckad-full-002-q10"
  "ckad-full-002-q11"
  "ckad-full-002-q12"
  "ckad-full-002-q13"
  "ckad-full-002-q14"
  "ckad-full-002-q15"
)

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up exam full-002 ..."
  for ns in "${NAMESPACES[@]}"; do
    kubectl delete namespace "$ns" --ignore-not-found --wait=false
  done
  echo "Cleanup requested for ${#NAMESPACES[@]} namespace(s)."
  exit 0
fi

echo "Preparing exam full-002 (15 tasks) ..."

for ns in "${NAMESPACES[@]}"; do
  kubectl get namespace "$ns" >/dev/null 2>&1 || kubectl create namespace "$ns"
done

echo ">> q01 (Deployment): applying setup to ckad-full-002-q01"
kubectl apply -f - <<'CKAD_SETUP_q01'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: gateway
  namespace: ckad-full-002-q01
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

CKAD_SETUP_q01

echo ">> q02 (Ingress): applying setup to ckad-full-002-q02"
kubectl apply -f - <<'CKAD_SETUP_q02'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: inventory
  namespace: ckad-full-002-q02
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
---
apiVersion: v1
kind: Service
metadata:
  name: inventory-svc
  namespace: ckad-full-002-q02
spec:
  selector:
    app: inventory
  ports:
  - port: 80
    targetPort: 80
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: inventory-ing
  namespace: ckad-full-002-q02
spec:
  rules:
  - host: inventory.local
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: inventory-missing
            port:
              number: 9090

CKAD_SETUP_q02

echo ">> q05 (PVC): applying setup to ckad-full-002-q05"
kubectl apply -f - <<'CKAD_SETUP_q05'
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: shipping-data
  namespace: ckad-full-002-q05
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
  name: shipping
  namespace: ckad-full-002-q05
  labels:
    app: shipping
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
      claimName: shipping-storage

CKAD_SETUP_q05

echo ">> q06 (Service): applying setup to ckad-full-002-q06"
kubectl apply -f - <<'CKAD_SETUP_q06'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: checkout
  namespace: ckad-full-002-q06
spec:
  replicas: 2
  selector:
    matchLabels:
      app: checkout
  template:
    metadata:
      labels:
        app: checkout
    spec:
      containers:
      - name: web
        image: nginx:1.27
        ports:
        - containerPort: 80

CKAD_SETUP_q06

echo ">> q07 (ConfigMap): applying setup to ckad-full-002-q07"
kubectl apply -f - <<'CKAD_SETUP_q07'
apiVersion: v1
kind: ConfigMap
metadata:
  name: payments-config
  namespace: ckad-full-002-q07
data:
  LOG_LEVEL: info
---
apiVersion: v1
kind: Pod
metadata:
  name: payments
  namespace: ckad-full-002-q07
  labels:
    app: payments
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh", "-c", "echo mode=$APP_MODE; sleep 3600"]
    env:
    - name: APP_MODE
      valueFrom:
        configMapKeyRef:
          name: payments-config
          key: APP_MODE

CKAD_SETUP_q07

echo ">> q08 (Jobs): applying setup to ckad-full-002-q08"
kubectl apply -f - <<'CKAD_SETUP_q08'
apiVersion: batch/v1
kind: Job
metadata:
  name: reporting-migrate
  namespace: ckad-full-002-q08
spec:
  backoffLimit: 2
  template:
    metadata:
      labels:
        job: reporting-migrate
    spec:
      restartPolicy: Never
      containers:
      - name: migrate
        image: busybox:1.36
        command: ["sh", "-c", "exit 1"]

CKAD_SETUP_q08

echo ">> q10 (Service): applying setup to ckad-full-002-q10"
kubectl apply -f - <<'CKAD_SETUP_q10'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ledger
  namespace: ckad-full-002-q10
spec:
  replicas: 2
  selector:
    matchLabels:
      app: ledger
  template:
    metadata:
      labels:
        app: ledger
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
  name: ledger-svc
  namespace: ckad-full-002-q10
spec:
  selector:
    app: ledger-old
  ports:
  - port: 80
    targetPort: 8080

CKAD_SETUP_q10

echo ">> q11 (Probes): applying setup to ckad-full-002-q11"
kubectl apply -f - <<'CKAD_SETUP_q11'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: billing
  namespace: ckad-full-002-q11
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
        image: nginx:1.27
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

echo ">> q13 (Deployment): applying setup to ckad-full-002-q13"
kubectl apply -f - <<'CKAD_SETUP_q13'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ledger
  namespace: ckad-full-002-q13
spec:
  replicas: 2
  selector:
    matchLabels:
      app: ledger
  template:
    metadata:
      labels:
        app: ledger-v2
    spec:
      containers:
      - name: web
        image: nginx:1.27
        ports:
        - containerPort: 80

CKAD_SETUP_q13

echo ">> q14 (CronJobs): applying setup to ckad-full-002-q14"
kubectl apply -f - <<'CKAD_SETUP_q14'
apiVersion: batch/v1
kind: CronJob
metadata:
  name: shipping-report
  namespace: ckad-full-002-q14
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

CKAD_SETUP_q14

echo ">> q15 (Secret): applying setup to ckad-full-002-q15"
kubectl apply -f - <<'CKAD_SETUP_q15'
apiVersion: v1
kind: Secret
metadata:
  name: gateway-db
  namespace: ckad-full-002-q15
type: Opaque
stringData:
  DB_PASSWORD: s3cr3t-pw
---
apiVersion: v1
kind: Pod
metadata:
  name: gateway
  namespace: ckad-full-002-q15
  labels:
    app: gateway
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["sh", "-c", "test -n \"$DB_PASSWORD\" && sleep 3600"]
    env:
    - name: DB_PASSWORD
      valueFrom:
        secretKeyRef:
          name: gateway-db
          key: DATABASE_PASSWORD

CKAD_SETUP_q15

echo
echo "Setup complete for exam full-002."
echo "Read task.md, solve the tasks, then run: bash grader.sh"
