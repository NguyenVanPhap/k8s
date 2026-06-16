#!/usr/bin/env bash
# setup.sh - CKAD Simulator exam full-001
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
  "ckad-full-001-q01"
  "ckad-full-001-q02"
  "ckad-full-001-q03"
  "ckad-full-001-q04"
  "ckad-full-001-q05"
  "ckad-full-001-q06"
  "ckad-full-001-q07"
  "ckad-full-001-q08"
  "ckad-full-001-q09"
  "ckad-full-001-q10"
  "ckad-full-001-q11"
  "ckad-full-001-q12"
  "ckad-full-001-q13"
  "ckad-full-001-q14"
  "ckad-full-001-q15"
)

if [ "${1:-}" = "--clean" ]; then
  echo "Cleaning up exam full-001 ..."
  for ns in "${NAMESPACES[@]}"; do
    kubectl delete namespace "$ns" --ignore-not-found --wait=false
  done
  echo "Cleanup requested for ${#NAMESPACES[@]} namespace(s)."
  exit 0
fi

echo "Preparing exam full-001 (15 tasks) ..."

for ns in "${NAMESPACES[@]}"; do
  kubectl get namespace "$ns" >/dev/null 2>&1 || kubectl create namespace "$ns"
done

echo ">> q01 (Secret): applying setup to ckad-full-001-q01"
kubectl apply -f - <<'CKAD_SETUP_q01'
apiVersion: v1
kind: Secret
metadata:
  name: gateway-db
  namespace: ckad-full-001-q01
type: Opaque
stringData:
  DB_PASSWORD: s3cr3t-pw
---
apiVersion: v1
kind: Pod
metadata:
  name: gateway
  namespace: ckad-full-001-q01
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

CKAD_SETUP_q01

echo ">> q02 (CronJobs): applying setup to ckad-full-001-q02"
kubectl apply -f - <<'CKAD_SETUP_q02'
apiVersion: batch/v1
kind: CronJob
metadata:
  name: notifier-report
  namespace: ckad-full-001-q02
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

CKAD_SETUP_q02

echo ">> q03 (Service): applying setup to ckad-full-001-q03"
kubectl apply -f - <<'CKAD_SETUP_q03'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: profile
  namespace: ckad-full-001-q03
spec:
  replicas: 2
  selector:
    matchLabels:
      app: profile
  template:
    metadata:
      labels:
        app: profile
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
  name: profile-svc
  namespace: ckad-full-001-q03
spec:
  selector:
    app: profile-old
  ports:
  - port: 80
    targetPort: 8080

CKAD_SETUP_q03

echo ">> q04 (Ingress): applying setup to ckad-full-001-q04"
kubectl apply -f - <<'CKAD_SETUP_q04'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: search
  namespace: ckad-full-001-q04
spec:
  replicas: 1
  selector:
    matchLabels:
      app: search
  template:
    metadata:
      labels:
        app: search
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
  name: search-svc
  namespace: ckad-full-001-q04
spec:
  selector:
    app: search
  ports:
  - port: 80
    targetPort: 80
---
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: search-ing
  namespace: ckad-full-001-q04
spec:
  rules:
  - host: search.local
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: search-missing
            port:
              number: 9090

CKAD_SETUP_q04

echo ">> q05 (Service): applying setup to ckad-full-001-q05"
kubectl apply -f - <<'CKAD_SETUP_q05'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: checkout
  namespace: ckad-full-001-q05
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
        image: httpd:2.4
        ports:
        - containerPort: 80

CKAD_SETUP_q05

echo ">> q07 (PVC): applying setup to ckad-full-001-q07"
kubectl apply -f - <<'CKAD_SETUP_q07'
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: inventory-data
  namespace: ckad-full-001-q07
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
  name: inventory
  namespace: ckad-full-001-q07
  labels:
    app: inventory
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
      claimName: inventory-storage

CKAD_SETUP_q07

echo ">> q08 (Ingress): applying setup to ckad-full-001-q08"
kubectl apply -f - <<'CKAD_SETUP_q08'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: payments
  namespace: ckad-full-001-q08
spec:
  replicas: 1
  selector:
    matchLabels:
      app: payments
  template:
    metadata:
      labels:
        app: payments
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
  name: payments-svc
  namespace: ckad-full-001-q08
spec:
  selector:
    app: payments
  ports:
  - port: 80
    targetPort: 80

CKAD_SETUP_q08

echo ">> q09 (Deployment): applying setup to ckad-full-001-q09"
kubectl apply -f - <<'CKAD_SETUP_q09'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: gateway
  namespace: ckad-full-001-q09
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
        image: nginx:1.99.9-nope
        ports:
        - containerPort: 80

CKAD_SETUP_q09

echo ">> q12 (Multi-container Pods): applying setup to ckad-full-001-q12"
kubectl apply -f - <<'CKAD_SETUP_q12'
apiVersion: v1
kind: Pod
metadata:
  name: reporting
  namespace: ckad-full-001-q12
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

CKAD_SETUP_q12

echo ">> q13 (Probes): applying setup to ckad-full-001-q13"
kubectl apply -f - <<'CKAD_SETUP_q13'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: gateway
  namespace: ckad-full-001-q13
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

CKAD_SETUP_q13

echo ">> q14 (Deployment): applying setup to ckad-full-001-q14"
kubectl apply -f - <<'CKAD_SETUP_q14'
apiVersion: apps/v1
kind: Deployment
metadata:
  name: notifier
  namespace: ckad-full-001-q14
spec:
  replicas: 2
  selector:
    matchLabels:
      app: notifier
  template:
    metadata:
      labels:
        app: notifier-v2
    spec:
      containers:
      - name: web
        image: nginx:1.27
        ports:
        - containerPort: 80

CKAD_SETUP_q14

echo ">> q15 (ConfigMap): applying setup to ckad-full-001-q15"
kubectl apply -f - <<'CKAD_SETUP_q15'
apiVersion: v1
kind: ConfigMap
metadata:
  name: payments-config
  namespace: ckad-full-001-q15
data:
  LOG_LEVEL: info
---
apiVersion: v1
kind: Pod
metadata:
  name: payments
  namespace: ckad-full-001-q15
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

CKAD_SETUP_q15

echo
echo "Setup complete for exam full-001."
echo "Read task.md, solve the tasks, then run: bash grader.sh"
