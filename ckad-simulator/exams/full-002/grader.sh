#!/usr/bin/env bash
# grader.sh - CKAD Simulator exam full-002
# Auto-generated. Verifies your solution with kubectl and scores out of 100.
set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=grader_lib.sh
source "$SCRIPT_DIR/grader_lib.sh"

require_kubectl

printf "${C_BOLD}CKAD Simulator - grading exam full-002${C_RST}\n"
printf "Tasks: 15   Total points: 100   Pass mark: 66\n"

# ---------------------------------------------------------------------------
# q01 - Repair the stuck gateway Deployment (Deployment / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q01"
section "q01: Repair the stuck gateway Deployment  [ns: ckad-full-002-q01]"

check_q01_R1() {
  deploy_available gateway
}
grade 3 "q01 R1: Deployment gateway has 3 ready replicas" check_q01_R1
check_q01_R2() {
  field_eq deployment gateway '{.spec.template.spec.containers[0].image}' 'httpd:2.4'
}
grade 3 "q01 R2: Deployment gateway uses image httpd:2.4" check_q01_R2
check_q01_R3() {
  field_eq deployment gateway '{.spec.replicas}' '3'
}
grade 2 "q01 R3: Deployment gateway still declares replicas: 3" check_q01_R3

# ---------------------------------------------------------------------------
# q02 - Fix the inventory Ingress backend (Ingress / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q02"
section "q02: Fix the inventory Ingress backend  [ns: ckad-full-002-q02]"

check_q02_R1() {
  field_eq ingress inventory-ing '{.spec.rules[0].http.paths[0].backend.service.name}' 'inventory-svc'
}
grade 3 "q02 R1: Ingress backend service name is inventory-svc" check_q02_R1
check_q02_R2() {
  field_eq ingress inventory-ing '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
}
grade 3 "q02 R2: Ingress backend service port is 80" check_q02_R2
check_q02_R3() {
  endpoints_present inventory-svc
}
grade 2 "q02 R3: Service inventory-svc exists with at least one endpoint" check_q02_R3

# ---------------------------------------------------------------------------
# q03 - Create the checkout Deployment (Deployment / create)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q03"
section "q03: Create the checkout Deployment  [ns: ckad-full-002-q03]"

check_q03_R1() {
  field_eq deployment checkout '{.spec.template.spec.containers[0].image}' 'nginx:1.27'
}
grade 2 "q03 R1: Deployment checkout exists with image nginx:1.27" check_q03_R1
check_q03_R2() {
  field_eq deployment checkout '{.spec.replicas}' '3'
}
grade 2 "q03 R2: Deployment checkout declares replicas: 3" check_q03_R2
check_q03_R3() {
  field_eq deployment checkout '{.spec.template.spec.containers[0].resources.requests.cpu}' '50m' \
    && field_eq deployment checkout '{.spec.template.spec.containers[0].resources.requests.memory}' '64Mi'
}
grade 3 "q03 R3: Container requests cpu=50m and memory=64Mi" check_q03_R3
check_q03_R4() {
  deploy_available checkout
}
grade 3 "q03 R4: Deployment checkout is fully available" check_q03_R4

# ---------------------------------------------------------------------------
# q04 - Add readiness and liveness probes to catalog (Probes / create)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q04"
section "q04: Add readiness and liveness probes to catalog  [ns: ckad-full-002-q04]"

check_q04_R1() {
  field_eq deployment catalog '{.spec.template.spec.containers[0].readinessProbe.httpGet.path}' '/' \
    && field_eq deployment catalog '{.spec.template.spec.containers[0].readinessProbe.httpGet.port}' '80'
}
grade 3 "q04 R1: Readiness probe is HTTP GET / on port 80" check_q04_R1
check_q04_R2() {
  field_eq deployment catalog '{.spec.template.spec.containers[0].livenessProbe.tcpSocket.port}' '80'
}
grade 3 "q04 R2: Liveness probe is a TCP socket on port 80" check_q04_R2
check_q04_R3() {
  deploy_available catalog
}
grade 2 "q04 R3: Deployment catalog is available" check_q04_R3

# ---------------------------------------------------------------------------
# q05 - Fix the PVC reference for shipping (PVC / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q05"
section "q05: Fix the PVC reference for shipping  [ns: ckad-full-002-q05]"

check_q05_R1() {
  field_eq pod shipping '{.spec.volumes[?(@.name=="data")].persistentVolumeClaim.claimName}' 'shipping-data'
}
grade 3 "q05 R1: Pod shipping references PVC shipping-data" check_q05_R1
check_q05_R2() {
  field_eq pvc shipping-data '{.status.phase}' 'Bound'
}
grade 3 "q05 R2: PVC shipping-data is Bound" check_q05_R2
check_q05_R3() {
  pods_ready_by_label 'app=shipping'
}
grade 2 "q05 R3: Pod shipping is Running and ready" check_q05_R3

# ---------------------------------------------------------------------------
# q06 - Expose checkout with a ClusterIP Service (Service / create)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q06"
section "q06: Expose checkout with a ClusterIP Service  [ns: ckad-full-002-q06]"

check_q06_R1() {
  field_eq service checkout-svc '{.spec.type}' 'ClusterIP'
}
grade 2 "q06 R1: Service checkout-svc is type ClusterIP" check_q06_R1
check_q06_R2() {
  field_eq service checkout-svc '{.spec.ports[0].port}' '8080' \
    && field_eq service checkout-svc '{.spec.ports[0].targetPort}' '80'
}
grade 3 "q06 R2: Service checkout-svc listens on port 8080 -> targetPort 80" check_q06_R2
check_q06_R3() {
  endpoints_present checkout-svc
}
grade 2 "q06 R3: Service checkout-svc has at least one endpoint" check_q06_R3

# ---------------------------------------------------------------------------
# q07 - Fix the missing ConfigMap key for payments (ConfigMap / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q07"
section "q07: Fix the missing ConfigMap key for payments  [ns: ckad-full-002-q07]"

check_q07_R1() {
  field_eq configmap payments-config '{.data.APP_MODE}' 'production'
}
grade 2 "q07 R1: ConfigMap payments-config has APP_MODE=production" check_q07_R1
check_q07_R2() {
  field_eq configmap payments-config '{.data.LOG_LEVEL}' 'info'
}
grade 2 "q07 R2: ConfigMap payments-config still has LOG_LEVEL=info" check_q07_R2
check_q07_R3() {
  pods_ready_by_label 'app=payments'
}
grade 2 "q07 R3: Pod payments is Running and ready" check_q07_R3

# ---------------------------------------------------------------------------
# q08 - Make the reporting-migrate Job complete (Jobs / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q08"
section "q08: Make the reporting-migrate Job complete  [ns: ckad-full-002-q08]"

check_q08_R1() {
  job_complete reporting-migrate
}
grade 3 "q08 R1: Job reporting-migrate reports Complete" check_q08_R1
check_q08_R2() {
  field_eq job reporting-migrate '{.status.succeeded}' '1'
}
grade 2 "q08 R2: Job reporting-migrate has 1 succeeded pod" check_q08_R2

# ---------------------------------------------------------------------------
# q09 - Create a PVC and mount it in inventory (PVC / create)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q09"
section "q09: Create a PVC and mount it in inventory  [ns: ckad-full-002-q09]"

check_q09_R1() {
  field_eq pvc inventory-pvc '{.spec.resources.requests.storage}' '256Mi' \
    && field_contains pvc inventory-pvc '{.spec.accessModes[0]}' 'ReadWriteOnce'
}
grade 2 "q09 R1: PVC inventory-pvc requests 256Mi ReadWriteOnce" check_q09_R1
check_q09_R2() {
  field_eq pvc inventory-pvc '{.status.phase}' 'Bound'
}
grade 2 "q09 R2: PVC inventory-pvc is Bound" check_q09_R2
check_q09_R3() {
  field_eq pod inventory '{.spec.volumes[?(@.name=="store")].persistentVolumeClaim.claimName}' 'inventory-pvc' \
    && pods_ready_by_label 'app=inventory'
}
grade 2 "q09 R3: Pod inventory mounts inventory-pvc at /srv and is Running" check_q09_R3

# ---------------------------------------------------------------------------
# q10 - Restore endpoints for Service ledger-svc (Service / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q10"
section "q10: Restore endpoints for Service ledger-svc  [ns: ckad-full-002-q10]"

check_q10_R1() {
  field_eq service ledger-svc '{.spec.selector.app}' 'ledger'
}
grade 2 "q10 R1: Service ledger-svc selector is app=ledger" check_q10_R1
check_q10_R2() {
  field_eq service ledger-svc '{.spec.ports[0].targetPort}' '80'
}
grade 2 "q10 R2: Service ledger-svc targetPort is 80" check_q10_R2
check_q10_R3() {
  endpoints_present ledger-svc
}
grade 3 "q10 R3: Service ledger-svc has at least one endpoint" check_q10_R3

# ---------------------------------------------------------------------------
# q11 - Tame the liveness probe for billing (Probes / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q11"
section "q11: Tame the liveness probe for billing  [ns: ckad-full-002-q11]"

check_q11_R1() {
  field_eq deployment billing '{.spec.template.spec.containers[0].livenessProbe.httpGet.path}' '/'
}
grade 2 "q11 R1: Liveness probe path is / (a path the server serves)" check_q11_R1
check_q11_R2() {
  deploy_available billing
}
grade 2 "q11 R2: Deployment billing is available" check_q11_R2
check_q11_R3() {
  restarts_zero 'app=billing'
}
grade 2 "q11 R3: billing Pods have 0 restarts" check_q11_R3

# ---------------------------------------------------------------------------
# q12 - Mount a Secret as a volume in orders (Secret / create)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q12"
section "q12: Mount a Secret as a volume in orders  [ns: ckad-full-002-q12]"

check_q12_R1() {
  field_nonempty secret orders-tls-meta '{.data.api-token}'
}
grade 2 "q12 R1: Secret orders-tls-meta contains key api-token" check_q12_R1
check_q12_R2() {
  field_eq pod orders '{.spec.containers[0].volumeMounts[?(@.name=="secret-vol")].mountPath}' '/etc/secret'
}
grade 2 "q12 R2: Pod orders mounts the secret volume at /etc/secret" check_q12_R2
check_q12_R3() {
  field_eq pod orders '{.spec.volumes[?(@.name=="secret-vol")].secret.secretName}' 'orders-tls-meta'
}
grade 2 "q12 R3: Pod orders volume sources Secret orders-tls-meta" check_q12_R3
check_q12_R4() {
  pods_ready_by_label 'app=orders'
}
grade 2 "q12 R4: Pod orders is Running and ready" check_q12_R4

# ---------------------------------------------------------------------------
# q13 - Fix the ledger Deployment selector mismatch (Deployment / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q13"
section "q13: Fix the ledger Deployment selector mismatch  [ns: ckad-full-002-q13]"

check_q13_R1() {
  field_eq deployment ledger '{.spec.template.metadata.labels.app}' 'ledger'
}
grade 2 "q13 R1: Pod template label app=ledger matches the selector" check_q13_R1
check_q13_R2() {
  deploy_available ledger
}
grade 3 "q13 R2: Deployment ledger has 2 ready replicas" check_q13_R2

# ---------------------------------------------------------------------------
# q14 - Repair the shipping-report CronJob schedule (CronJobs / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q14"
section "q14: Repair the shipping-report CronJob schedule  [ns: ckad-full-002-q14]"

check_q14_R1() {
  field_eq cronjob shipping-report '{.spec.schedule}' '*/5 * * * *'
}
grade 2 "q14 R1: CronJob shipping-report schedule is '*/5 * * * *'" check_q14_R1
check_q14_R2() {
  field_eq cronjob shipping-report '{.spec.suspend}' 'false'
}
grade 2 "q14 R2: CronJob shipping-report is not suspended" check_q14_R2

# ---------------------------------------------------------------------------
# q15 - Fix the Secret key reference for gateway (Secret / troubleshoot)
# ---------------------------------------------------------------------------
NS="ckad-full-002-q15"
section "q15: Fix the Secret key reference for gateway  [ns: ckad-full-002-q15]"

check_q15_R1() {
  field_eq pod gateway '{.spec.containers[0].env[0].valueFrom.secretKeyRef.key}' 'DB_PASSWORD'
}
grade 2 "q15 R1: Pod gateway secretKeyRef key is DB_PASSWORD" check_q15_R1
check_q15_R2() {
  pods_ready_by_label 'app=gateway'
}
grade 2 "q15 R2: Pod gateway is Running and ready" check_q15_R2

summary
