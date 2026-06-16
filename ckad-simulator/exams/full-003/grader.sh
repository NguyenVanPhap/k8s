#!/usr/bin/env bash
# grader.sh - CKAD Simulator exam full-003
# Auto-generated. Verifies your solution with kubectl and scores out of 100.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl

printf "${C_BOLD}CKAD Simulator - grading exam full-003${C_RST}\n"
printf "Tasks: 15   Total points: 100   Pass mark: 66\n"

# ---------------------------------------------------------------------------
# q01 - Add readiness and liveness probes to profile (Probes / create)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q01"
section "q01: Add readiness and liveness probes to profile  [ns: ckad-full-003-q01]"

check_q01_R1() {
  field_eq deployment profile '{.spec.template.spec.containers[0].readinessProbe.httpGet.path}' '/' \
    && field_eq deployment profile '{.spec.template.spec.containers[0].readinessProbe.httpGet.port}' '80'
}
grade 3 "q01 R1: Readiness probe is HTTP GET / on port 80" check_q01_R1
check_q01_R2() {
  field_eq deployment profile '{.spec.template.spec.containers[0].livenessProbe.tcpSocket.port}' '80'
}
grade 3 "q01 R2: Liveness probe is a TCP socket on port 80" check_q01_R2
check_q01_R3() {
  deploy_available profile
}
grade 2 "q01 R3: Deployment profile is available" check_q01_R3

# ---------------------------------------------------------------------------
# q02 - Create an Ingress for billing (Ingress / create)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q02"
section "q02: Create an Ingress for billing  [ns: ckad-full-003-q02]"

check_q02_R1() {
  field_eq ingress billing-ing '{.spec.rules[0].host}' 'billing.example.com'
}
grade 2 "q02 R1: Ingress billing-ing host is billing.example.com" check_q02_R1
check_q02_R2() {
  field_eq ingress billing-ing '{.spec.rules[0].http.paths[0].path}' '/app' \
    && field_eq ingress billing-ing '{.spec.rules[0].http.paths[0].pathType}' 'Prefix'
}
grade 3 "q02 R2: Ingress path is /app with pathType Prefix" check_q02_R2
check_q02_R3() {
  field_eq ingress billing-ing '{.spec.rules[0].http.paths[0].backend.service.name}' 'billing-svc' \
    && field_eq ingress billing-ing '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
}
grade 3 "q02 R3: Ingress backend is billing-svc:80" check_q02_R3

# ---------------------------------------------------------------------------
# q03 - Fix the Secret key reference for payments (Secret / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q03"
section "q03: Fix the Secret key reference for payments  [ns: ckad-full-003-q03]"

check_q03_R1() {
  field_eq pod payments '{.spec.containers[0].env[0].valueFrom.secretKeyRef.key}' 'DB_PASSWORD'
}
grade 3 "q03 R1: Pod payments secretKeyRef key is DB_PASSWORD" check_q03_R1
check_q03_R2() {
  pods_ready_by_label 'app=payments'
}
grade 3 "q03 R2: Pod payments is Running and ready" check_q03_R2

# ---------------------------------------------------------------------------
# q04 - Repair the stuck gateway Deployment (Deployment / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q04"
section "q04: Repair the stuck gateway Deployment  [ns: ckad-full-003-q04]"

check_q04_R1() {
  deploy_available gateway
}
grade 3 "q04 R1: Deployment gateway has 3 ready replicas" check_q04_R1
check_q04_R2() {
  field_eq deployment gateway '{.spec.template.spec.containers[0].image}' 'httpd:2.4'
}
grade 3 "q04 R2: Deployment gateway uses image httpd:2.4" check_q04_R2
check_q04_R3() {
  field_eq deployment gateway '{.spec.replicas}' '3'
}
grade 2 "q04 R3: Deployment gateway still declares replicas: 3" check_q04_R3

# ---------------------------------------------------------------------------
# q05 - Make the ledger-migrate Job complete (Jobs / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q05"
section "q05: Make the ledger-migrate Job complete  [ns: ckad-full-003-q05]"

check_q05_R1() {
  job_complete ledger-migrate
}
grade 3 "q05 R1: Job ledger-migrate reports Complete" check_q05_R1
check_q05_R2() {
  field_eq job ledger-migrate '{.status.succeeded}' '1'
}
grade 2 "q05 R2: Job ledger-migrate has 1 succeeded pod" check_q05_R2

# ---------------------------------------------------------------------------
# q06 - Restore endpoints for Service shipping-svc (Service / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q06"
section "q06: Restore endpoints for Service shipping-svc  [ns: ckad-full-003-q06]"

check_q06_R1() {
  field_eq service shipping-svc '{.spec.selector.app}' 'shipping'
}
grade 3 "q06 R1: Service shipping-svc selector is app=shipping" check_q06_R1
check_q06_R2() {
  field_eq service shipping-svc '{.spec.ports[0].targetPort}' '80'
}
grade 2 "q06 R2: Service shipping-svc targetPort is 80" check_q06_R2
check_q06_R3() {
  endpoints_present shipping-svc
}
grade 3 "q06 R3: Service shipping-svc has at least one endpoint" check_q06_R3

# ---------------------------------------------------------------------------
# q07 - Create ConfigMap and wire it into billing (ConfigMap / create)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q07"
section "q07: Create ConfigMap and wire it into billing  [ns: ckad-full-003-q07]"

check_q07_R1() {
  field_eq configmap billing-settings '{.data.GREETING}' 'hello' \
    && field_eq configmap billing-settings '{.data.TIER}' 'backend'
}
grade 3 "q07 R1: ConfigMap billing-settings has GREETING=hello and TIER=backend" check_q07_R1
check_q07_R2() {
  field_eq pod billing '{.spec.containers[0].envFrom[0].configMapRef.name}' 'billing-settings'
}
grade 3 "q07 R2: Pod billing uses envFrom configMapRef billing-settings" check_q07_R2
check_q07_R3() {
  pods_ready_by_label 'app=billing'
}
grade 2 "q07 R3: Pod billing is Running and ready" check_q07_R3

# ---------------------------------------------------------------------------
# q08 - Expose billing with a ClusterIP Service (Service / create)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q08"
section "q08: Expose billing with a ClusterIP Service  [ns: ckad-full-003-q08]"

check_q08_R1() {
  field_eq service billing-svc '{.spec.type}' 'ClusterIP'
}
grade 2 "q08 R1: Service billing-svc is type ClusterIP" check_q08_R1
check_q08_R2() {
  field_eq service billing-svc '{.spec.ports[0].port}' '8080' \
    && field_eq service billing-svc '{.spec.ports[0].targetPort}' '80'
}
grade 3 "q08 R2: Service billing-svc listens on port 8080 -> targetPort 80" check_q08_R2
check_q08_R3() {
  endpoints_present billing-svc
}
grade 3 "q08 R3: Service billing-svc has at least one endpoint" check_q08_R3

# ---------------------------------------------------------------------------
# q09 - Repair the ledger-report CronJob schedule (CronJobs / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q09"
section "q09: Repair the ledger-report CronJob schedule  [ns: ckad-full-003-q09]"

check_q09_R1() {
  field_eq cronjob ledger-report '{.spec.schedule}' '*/5 * * * *'
}
grade 3 "q09 R1: CronJob ledger-report schedule is '*/5 * * * *'" check_q09_R1
check_q09_R2() {
  field_eq cronjob ledger-report '{.spec.suspend}' 'false'
}
grade 3 "q09 R2: CronJob ledger-report is not suspended" check_q09_R2

# ---------------------------------------------------------------------------
# q10 - Fix the shared volume in Pod reporting (Multi-container Pods / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q10"
section "q10: Fix the shared volume in Pod reporting  [ns: ckad-full-003-q10]"

check_q10_R1() {
  field_eq pod reporting '{.spec.containers[?(@.name=="reader")].volumeMounts[?(@.name=="shared")].mountPath}' '/data'
}
grade 2 "q10 R1: reader container mounts the shared volume at /data" check_q10_R1
check_q10_R2() {
  containers_ready reporting 2
}
grade 3 "q10 R2: Pod reporting has both containers ready (2/2)" check_q10_R2

# ---------------------------------------------------------------------------
# q11 - Tame the liveness probe for inventory (Probes / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q11"
section "q11: Tame the liveness probe for inventory  [ns: ckad-full-003-q11]"

check_q11_R1() {
  field_eq deployment inventory '{.spec.template.spec.containers[0].livenessProbe.httpGet.path}' '/'
}
grade 2 "q11 R1: Liveness probe path is / (a path the server serves)" check_q11_R1
check_q11_R2() {
  deploy_available inventory
}
grade 2 "q11 R2: Deployment inventory is available" check_q11_R2
check_q11_R3() {
  restarts_zero 'app=inventory'
}
grade 2 "q11 R3: inventory Pods have 0 restarts" check_q11_R3

# ---------------------------------------------------------------------------
# q12 - Fix the PVC reference for orders (PVC / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q12"
section "q12: Fix the PVC reference for orders  [ns: ckad-full-003-q12]"

check_q12_R1() {
  field_eq pod orders '{.spec.volumes[?(@.name=="data")].persistentVolumeClaim.claimName}' 'orders-data'
}
grade 2 "q12 R1: Pod orders references PVC orders-data" check_q12_R1
check_q12_R2() {
  field_eq pvc orders-data '{.status.phase}' 'Bound'
}
grade 2 "q12 R2: PVC orders-data is Bound" check_q12_R2
check_q12_R3() {
  pods_ready_by_label 'app=orders'
}
grade 2 "q12 R3: Pod orders is Running and ready" check_q12_R3

# ---------------------------------------------------------------------------
# q13 - Fix the missing ConfigMap key for search (ConfigMap / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q13"
section "q13: Fix the missing ConfigMap key for search  [ns: ckad-full-003-q13]"

check_q13_R1() {
  field_eq configmap search-config '{.data.APP_MODE}' 'production'
}
grade 2 "q13 R1: ConfigMap search-config has APP_MODE=production" check_q13_R1
check_q13_R2() {
  field_eq configmap search-config '{.data.LOG_LEVEL}' 'info'
}
grade 2 "q13 R2: ConfigMap search-config still has LOG_LEVEL=info" check_q13_R2
check_q13_R3() {
  pods_ready_by_label 'app=search'
}
grade 2 "q13 R3: Pod search is Running and ready" check_q13_R3

# ---------------------------------------------------------------------------
# q14 - Create the checkout-cleanup CronJob (CronJobs / create)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q14"
section "q14: Create the checkout-cleanup CronJob  [ns: ckad-full-003-q14]"

check_q14_R1() {
  field_eq cronjob checkout-cleanup '{.spec.schedule}' '0 2 * * *'
}
grade 2 "q14 R1: CronJob checkout-cleanup schedule is '0 2 * * *'" check_q14_R1
check_q14_R2() {
  field_eq cronjob checkout-cleanup '{.spec.jobTemplate.spec.template.spec.restartPolicy}' 'OnFailure'
}
grade 2 "q14 R2: Job template restartPolicy is OnFailure" check_q14_R2
check_q14_R3() {
  field_eq cronjob checkout-cleanup '{.spec.jobTemplate.spec.template.spec.containers[0].image}' 'busybox:1.36'
}
grade 2 "q14 R3: CronJob checkout-cleanup container image is busybox:1.36" check_q14_R3

# ---------------------------------------------------------------------------
# q15 - Fix the gateway Ingress backend (Ingress / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-003-q15"
section "q15: Fix the gateway Ingress backend  [ns: ckad-full-003-q15]"

check_q15_R1() {
  field_eq ingress gateway-ing '{.spec.rules[0].http.paths[0].backend.service.name}' 'gateway-svc'
}
grade 2 "q15 R1: Ingress backend service name is gateway-svc" check_q15_R1
check_q15_R2() {
  field_eq ingress gateway-ing '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
}
grade 2 "q15 R2: Ingress backend service port is 80" check_q15_R2
check_q15_R3() {
  endpoints_present gateway-svc
}
grade 2 "q15 R3: Service gateway-svc exists with at least one endpoint" check_q15_R3

summary
