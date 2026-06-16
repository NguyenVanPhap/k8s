#!/usr/bin/env bash
# grader.sh - CKAD Simulator exam full-001
# Auto-generated. Verifies your solution with kubectl and scores out of 100.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl

printf "${C_BOLD}CKAD Simulator - grading exam full-001${C_RST}\n"
printf "Tasks: 15   Total points: 100   Pass mark: 66\n"

# ---------------------------------------------------------------------------
# q01 - Fix the Secret key reference for gateway (Secret / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q01"
section "q01: Fix the Secret key reference for gateway  [ns: ckad-full-001-q01]"

check_q01_R1() {
  field_eq pod gateway '{.spec.containers[0].env[0].valueFrom.secretKeyRef.key}' 'DB_PASSWORD'
}
grade 3 "q01 R1: Pod gateway secretKeyRef key is DB_PASSWORD" check_q01_R1
check_q01_R2() {
  pods_ready_by_label 'app=gateway'
}
grade 3 "q01 R2: Pod gateway is Running and ready" check_q01_R2

# ---------------------------------------------------------------------------
# q02 - Repair the notifier-report CronJob schedule (CronJobs / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q02"
section "q02: Repair the notifier-report CronJob schedule  [ns: ckad-full-001-q02]"

check_q02_R1() {
  field_eq cronjob notifier-report '{.spec.schedule}' '*/5 * * * *'
}
grade 3 "q02 R1: CronJob notifier-report schedule is '*/5 * * * *'" check_q02_R1
check_q02_R2() {
  field_eq cronjob notifier-report '{.spec.suspend}' 'false'
}
grade 3 "q02 R2: CronJob notifier-report is not suspended" check_q02_R2

# ---------------------------------------------------------------------------
# q03 - Restore endpoints for Service profile-svc (Service / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q03"
section "q03: Restore endpoints for Service profile-svc  [ns: ckad-full-001-q03]"

check_q03_R1() {
  field_eq service profile-svc '{.spec.selector.app}' 'profile'
}
grade 3 "q03 R1: Service profile-svc selector is app=profile" check_q03_R1
check_q03_R2() {
  field_eq service profile-svc '{.spec.ports[0].targetPort}' '80'
}
grade 2 "q03 R2: Service profile-svc targetPort is 80" check_q03_R2
check_q03_R3() {
  endpoints_present profile-svc
}
grade 3 "q03 R3: Service profile-svc has at least one endpoint" check_q03_R3

# ---------------------------------------------------------------------------
# q04 - Fix the search Ingress backend (Ingress / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q04"
section "q04: Fix the search Ingress backend  [ns: ckad-full-001-q04]"

check_q04_R1() {
  field_eq ingress search-ing '{.spec.rules[0].http.paths[0].backend.service.name}' 'search-svc'
}
grade 3 "q04 R1: Ingress backend service name is search-svc" check_q04_R1
check_q04_R2() {
  field_eq ingress search-ing '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
}
grade 3 "q04 R2: Ingress backend service port is 80" check_q04_R2
check_q04_R3() {
  endpoints_present search-svc
}
grade 2 "q04 R3: Service search-svc exists with at least one endpoint" check_q04_R3

# ---------------------------------------------------------------------------
# q05 - Expose checkout with a ClusterIP Service (Service / create)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q05"
section "q05: Expose checkout with a ClusterIP Service  [ns: ckad-full-001-q05]"

check_q05_R1() {
  field_eq service checkout-svc '{.spec.type}' 'ClusterIP'
}
grade 2 "q05 R1: Service checkout-svc is type ClusterIP" check_q05_R1
check_q05_R2() {
  field_eq service checkout-svc '{.spec.ports[0].port}' '8080' \
    && field_eq service checkout-svc '{.spec.ports[0].targetPort}' '80'
}
grade 3 "q05 R2: Service checkout-svc listens on port 8080 -> targetPort 80" check_q05_R2
check_q05_R3() {
  endpoints_present checkout-svc
}
grade 3 "q05 R3: Service checkout-svc has at least one endpoint" check_q05_R3

# ---------------------------------------------------------------------------
# q06 - Create a parallel batch Job orders-batch (Jobs / create)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q06"
section "q06: Create a parallel batch Job orders-batch  [ns: ckad-full-001-q06]"

check_q06_R1() {
  field_eq job orders-batch '{.spec.completions}' '4' \
    && field_eq job orders-batch '{.spec.parallelism}' '2'
}
grade 3 "q06 R1: Job orders-batch has completions=4 and parallelism=2" check_q06_R1
check_q06_R2() {
  field_eq job orders-batch '{.spec.template.spec.restartPolicy}' 'Never'
}
grade 2 "q06 R2: Job orders-batch restartPolicy is Never" check_q06_R2
check_q06_R3() {
  job_complete orders-batch
}
grade 3 "q06 R3: Job orders-batch reports Complete" check_q06_R3

# ---------------------------------------------------------------------------
# q07 - Fix the PVC reference for inventory (PVC / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q07"
section "q07: Fix the PVC reference for inventory  [ns: ckad-full-001-q07]"

check_q07_R1() {
  field_eq pod inventory '{.spec.volumes[?(@.name=="data")].persistentVolumeClaim.claimName}' 'inventory-data'
}
grade 3 "q07 R1: Pod inventory references PVC inventory-data" check_q07_R1
check_q07_R2() {
  field_eq pvc inventory-data '{.status.phase}' 'Bound'
}
grade 2 "q07 R2: PVC inventory-data is Bound" check_q07_R2
check_q07_R3() {
  pods_ready_by_label 'app=inventory'
}
grade 2 "q07 R3: Pod inventory is Running and ready" check_q07_R3

# ---------------------------------------------------------------------------
# q08 - Create an Ingress for payments (Ingress / create)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q08"
section "q08: Create an Ingress for payments  [ns: ckad-full-001-q08]"

check_q08_R1() {
  field_eq ingress payments-ing '{.spec.rules[0].host}' 'payments.example.com'
}
grade 2 "q08 R1: Ingress payments-ing host is payments.example.com" check_q08_R1
check_q08_R2() {
  field_eq ingress payments-ing '{.spec.rules[0].http.paths[0].path}' '/app' \
    && field_eq ingress payments-ing '{.spec.rules[0].http.paths[0].pathType}' 'Prefix'
}
grade 2 "q08 R2: Ingress path is /app with pathType Prefix" check_q08_R2
check_q08_R3() {
  field_eq ingress payments-ing '{.spec.rules[0].http.paths[0].backend.service.name}' 'payments-svc' \
    && field_eq ingress payments-ing '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
}
grade 2 "q08 R3: Ingress backend is payments-svc:80" check_q08_R3

# ---------------------------------------------------------------------------
# q09 - Repair the stuck gateway Deployment (Deployment / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q09"
section "q09: Repair the stuck gateway Deployment  [ns: ckad-full-001-q09]"

check_q09_R1() {
  deploy_available gateway
}
grade 3 "q09 R1: Deployment gateway has 3 ready replicas" check_q09_R1
check_q09_R2() {
  field_eq deployment gateway '{.spec.template.spec.containers[0].image}' 'nginx:1.27'
}
grade 2 "q09 R2: Deployment gateway uses image nginx:1.27" check_q09_R2
check_q09_R3() {
  field_eq deployment gateway '{.spec.replicas}' '3'
}
grade 2 "q09 R3: Deployment gateway still declares replicas: 3" check_q09_R3

# ---------------------------------------------------------------------------
# q10 - Create the auth-cleanup CronJob (CronJobs / create)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q10"
section "q10: Create the auth-cleanup CronJob  [ns: ckad-full-001-q10]"

check_q10_R1() {
  field_eq cronjob auth-cleanup '{.spec.schedule}' '0 2 * * *'
}
grade 2 "q10 R1: CronJob auth-cleanup schedule is '0 2 * * *'" check_q10_R1
check_q10_R2() {
  field_eq cronjob auth-cleanup '{.spec.jobTemplate.spec.template.spec.restartPolicy}' 'OnFailure'
}
grade 2 "q10 R2: Job template restartPolicy is OnFailure" check_q10_R2
check_q10_R3() {
  field_eq cronjob auth-cleanup '{.spec.jobTemplate.spec.template.spec.containers[0].image}' 'busybox:1.36'
}
grade 2 "q10 R3: CronJob auth-cleanup container image is busybox:1.36" check_q10_R3

# ---------------------------------------------------------------------------
# q11 - Create the payments Deployment (Deployment / create)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q11"
section "q11: Create the payments Deployment  [ns: ckad-full-001-q11]"

check_q11_R1() {
  field_eq deployment payments '{.spec.template.spec.containers[0].image}' 'httpd:2.4'
}
grade 2 "q11 R1: Deployment payments exists with image httpd:2.4" check_q11_R1
check_q11_R2() {
  field_eq deployment payments '{.spec.replicas}' '4'
}
grade 2 "q11 R2: Deployment payments declares replicas: 4" check_q11_R2
check_q11_R3() {
  field_eq deployment payments '{.spec.template.spec.containers[0].resources.requests.cpu}' '50m' \
    && field_eq deployment payments '{.spec.template.spec.containers[0].resources.requests.memory}' '64Mi'
}
grade 2 "q11 R3: Container requests cpu=50m and memory=64Mi" check_q11_R3
check_q11_R4() {
  deploy_available payments
}
grade 2 "q11 R4: Deployment payments is fully available" check_q11_R4

# ---------------------------------------------------------------------------
# q12 - Fix the shared volume in Pod reporting (Multi-container Pods / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q12"
section "q12: Fix the shared volume in Pod reporting  [ns: ckad-full-001-q12]"

check_q12_R1() {
  field_eq pod reporting '{.spec.containers[?(@.name=="reader")].volumeMounts[?(@.name=="shared")].mountPath}' '/data'
}
grade 2 "q12 R1: reader container mounts the shared volume at /data" check_q12_R1
check_q12_R2() {
  containers_ready reporting 2
}
grade 3 "q12 R2: Pod reporting has both containers ready (2/2)" check_q12_R2

# ---------------------------------------------------------------------------
# q13 - Tame the liveness probe for gateway (Probes / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q13"
section "q13: Tame the liveness probe for gateway  [ns: ckad-full-001-q13]"

check_q13_R1() {
  field_eq deployment gateway '{.spec.template.spec.containers[0].livenessProbe.httpGet.path}' '/'
}
grade 2 "q13 R1: Liveness probe path is / (a path the server serves)" check_q13_R1
check_q13_R2() {
  deploy_available gateway
}
grade 2 "q13 R2: Deployment gateway is available" check_q13_R2
check_q13_R3() {
  restarts_zero 'app=gateway'
}
grade 2 "q13 R3: gateway Pods have 0 restarts" check_q13_R3

# ---------------------------------------------------------------------------
# q14 - Fix the notifier Deployment selector mismatch (Deployment / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q14"
section "q14: Fix the notifier Deployment selector mismatch  [ns: ckad-full-001-q14]"

check_q14_R1() {
  field_eq deployment notifier '{.spec.template.metadata.labels.app}' 'notifier'
}
grade 2 "q14 R1: Pod template label app=notifier matches the selector" check_q14_R1
check_q14_R2() {
  deploy_available notifier
}
grade 3 "q14 R2: Deployment notifier has 2 ready replicas" check_q14_R2

# ---------------------------------------------------------------------------
# q15 - Fix the missing ConfigMap key for payments (ConfigMap / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-001-q15"
section "q15: Fix the missing ConfigMap key for payments  [ns: ckad-full-001-q15]"

check_q15_R1() {
  field_eq configmap payments-config '{.data.APP_MODE}' 'production'
}
grade 2 "q15 R1: ConfigMap payments-config has APP_MODE=production" check_q15_R1
check_q15_R2() {
  field_eq configmap payments-config '{.data.LOG_LEVEL}' 'info'
}
grade 2 "q15 R2: ConfigMap payments-config still has LOG_LEVEL=info" check_q15_R2
check_q15_R3() {
  pods_ready_by_label 'app=payments'
}
grade 2 "q15 R3: Pod payments is Running and ready" check_q15_R3

summary
