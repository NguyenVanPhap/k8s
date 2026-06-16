# CKAD Simulator Exam full-003

> Auto-generated practice exam. Style mirrors the real CKAD: hands-on tasks
> only, no theory. Work entirely with `kubectl` against your cluster.

| Field | Value |
|-------|-------|
| Exam ID | `full-003` |
| Tasks | 15 |
| Total points | 100 |
| Pass mark | 66 / 100 |
| Time limit | 114 min (est.) |
| Troubleshooting | 10 |
| Creation | 5 |

## Rules

- Each task is isolated in its own namespace (shown per task). Do **not**
  rename namespaces.
- Deliver working resources in the cluster; the grader inspects live objects.
- You may use imperative `kubectl` commands or declarative YAML.

## Workflow

```bash
bash setup.sh            # deploy broken / scaffold resources
#   ... solve the tasks below ...
bash grader.sh           # score your work out of 100
bash setup.sh --clean    # remove all exam namespaces when done
```

## Task overview

| # | Topic | Type | Points | Est. | Namespace |
|---|-------|------|--------|------|-----------|
| q01 | Probes | create | 8 | 9m | `ckad-full-003-q01` |
| q02 | Ingress | create | 8 | 8m | `ckad-full-003-q02` |
| q03 | Secret | troubleshoot | 6 | 7m | `ckad-full-003-q03` |
| q04 | Deployment | troubleshoot | 8 | 8m | `ckad-full-003-q04` |
| q05 | Jobs | troubleshoot | 5 | 7m | `ckad-full-003-q05` |
| q06 | Service | troubleshoot | 8 | 8m | `ckad-full-003-q06` |
| q07 | ConfigMap | create | 8 | 8m | `ckad-full-003-q07` |
| q08 | Service | create | 8 | 6m | `ckad-full-003-q08` |
| q09 | CronJobs | troubleshoot | 6 | 6m | `ckad-full-003-q09` |
| q10 | Multi-container Pods | troubleshoot | 5 | 9m | `ckad-full-003-q10` |
| q11 | Probes | troubleshoot | 6 | 9m | `ckad-full-003-q11` |
| q12 | PVC | troubleshoot | 6 | 8m | `ckad-full-003-q12` |
| q13 | ConfigMap | troubleshoot | 6 | 7m | `ckad-full-003-q13` |
| q14 | CronJobs | create | 6 | 6m | `ckad-full-003-q14` |
| q15 | Ingress | troubleshoot | 6 | 8m | `ckad-full-003-q15` |


---

## q01 - Add readiness and liveness probes to profile (8 points)

- Topic: Probes
- Type: create
- Namespace: `ckad-full-003-q01`
- Estimated time: 9 minutes

Create a Deployment `profile` (image `httpd:2.4`, container `web`, port
`80`, 1 replica, label `app: profile`) in namespace `ckad-full-003-q01` with:

- A **readiness** probe: HTTP GET `/` on port `80`,
  `initialDelaySeconds: 3`, `periodSeconds: 5`.
- A **liveness** probe: TCP socket on port `80`,
  `initialDelaySeconds: 10`, `periodSeconds: 15`.

The Deployment must become available.

**Graded requirements**

- (3 pts) R1: Readiness probe is HTTP GET / on port 80
- (3 pts) R2: Liveness probe is a TCP socket on port 80
- (2 pts) R3: Deployment profile is available


<details><summary>Hints</summary>

- `kubectl explain deployment.spec.template.spec.containers.readinessProbe`
- `Build the Deployment with --dry-run=client -o yaml then add probes`

</details>

---

## q02 - Create an Ingress for billing (8 points)

- Topic: Ingress
- Type: create
- Namespace: `ckad-full-003-q02`
- Estimated time: 8 minutes

A Deployment `billing` and Service `billing-svc` (port `80`) already run in
namespace `ckad-full-003-q02`.

Create an Ingress `billing-ing` that routes:

- Host: `billing.example.com`
- Path: `/app` with `pathType: Prefix`
- Backend: Service `billing-svc` on port `80`

**Graded requirements**

- (2 pts) R1: Ingress billing-ing host is billing.example.com
- (3 pts) R2: Ingress path is /app with pathType Prefix
- (3 pts) R3: Ingress backend is billing-svc:80


<details><summary>Hints</summary>

- `kubectl -n NS create ingress APP-ing --rule='HOST/app*=SVC:80' --dry-run=client -o yaml`
- `kubectl explain ingress.spec.rules.http.paths`

</details>

---

## q03 - Fix the Secret key reference for payments (6 points)

- Topic: Secret
- Type: troubleshoot
- Namespace: `ckad-full-003-q03`
- Estimated time: 7 minutes

Pod `payments` in namespace `ckad-full-003-q03` fails to start. It injects an
env var from Secret `payments-db`, but references a key that does not exist in
the Secret.

- Inspect the Secret keys and the Pod's `secretKeyRef`.
- Make the Pod reference the correct existing key so `DB_PASSWORD` is
  populated and the Pod runs.
- Do **not** change the Secret's data; fix the reference.
- You may delete and recreate the Pod.

**Graded requirements**

- (3 pts) R1: Pod payments secretKeyRef key is DB_PASSWORD
- (3 pts) R2: Pod payments is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS get secret SEC -o jsonpath='{.data}'; echo`
- `kubectl -n NS describe pod APP`

</details>

---

## q04 - Repair the stuck gateway Deployment (8 points)

- Topic: Deployment
- Type: troubleshoot
- Namespace: `ckad-full-003-q04`
- Estimated time: 8 minutes

The Deployment `gateway` in namespace `ckad-full-003-q04` was rolled out
with a bad image reference and is stuck: no Pods become ready.

- Investigate the rollout (`kubectl rollout status`, `describe`, events).
- Correct the container image so the Deployment becomes fully available
  with **3** ready replicas.
- Do **not** change the replica count, labels, or the container name.

The image should be a valid, pullable tag of the same image family
(`httpd:2.4`).

**Graded requirements**

- (3 pts) R1: Deployment gateway has 3 ready replicas
- (3 pts) R2: Deployment gateway uses image httpd:2.4
- (2 pts) R3: Deployment gateway still declares replicas: 3


<details><summary>Hints</summary>

- `kubectl -n NS rollout status deploy/APP`
- `kubectl -n NS get pods  # look for ImagePullBackOff / ErrImagePull`
- `kubectl -n NS set image deploy/APP web=IMAGE`

</details>

---

## q05 - Make the ledger-migrate Job complete (5 points)

- Topic: Jobs
- Type: troubleshoot
- Namespace: `ckad-full-003-q05`
- Estimated time: 7 minutes

Job `ledger-migrate` in namespace `ckad-full-003-q05` never completes: the
container command exits non-zero and the Job exhausts its backoff limit.

- The migration command should succeed. Replace the failing command with
  one that prints `migration complete` and exits `0`.
- Jobs are immutable in many fields, so delete and recreate `ledger-migrate`
  after fixing it.
- The Job must reach **Complete** (one successful completion).

**Graded requirements**

- (3 pts) R1: Job ledger-migrate reports Complete
- (2 pts) R2: Job ledger-migrate has 1 succeeded pod


<details><summary>Hints</summary>

- `kubectl -n NS get job JOB -o wide`
- `kubectl -n NS logs job/JOB`
- `kubectl -n NS delete job JOB  # then re-apply fixed manifest`

</details>

---

## q06 - Restore endpoints for Service shipping-svc (8 points)

- Topic: Service
- Type: troubleshoot
- Namespace: `ckad-full-003-q06`
- Estimated time: 8 minutes

Service `shipping-svc` in namespace `ckad-full-003-q06` has **no endpoints**, so
traffic never reaches the `shipping` Pods.

- Find why the Service selects no Pods and why the target port is wrong.
- Fix the Service so it selects the `shipping` Pods (`app: shipping`) and
  forwards `port: 80` to the container's `targetPort: 80`.
- The Service must list at least one ready endpoint.

**Graded requirements**

- (3 pts) R1: Service shipping-svc selector is app=shipping
- (2 pts) R2: Service shipping-svc targetPort is 80
- (3 pts) R3: Service shipping-svc has at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS get endpoints SVC`
- `kubectl -n NS describe svc SVC  # compare selector to pod labels`

</details>

---

## q07 - Create ConfigMap and wire it into billing (8 points)

- Topic: ConfigMap
- Type: create
- Namespace: `ckad-full-003-q07`
- Estimated time: 8 minutes

In namespace `ckad-full-003-q07`:

1. Create a ConfigMap `billing-settings` with these key/values:
   - `GREETING=hello`
   - `TIER=backend`
2. Create a Pod `billing` (image `busybox:1.36`, container name `app`) that
   loads **all** keys from `billing-settings` as environment variables using
   `envFrom`. Use command
   `["sh", "-c", "echo $GREETING $TIER; sleep 3600"]`.

The Pod must be `Running`.

**Graded requirements**

- (3 pts) R1: ConfigMap billing-settings has GREETING=hello and TIER=backend
- (3 pts) R2: Pod billing uses envFrom configMapRef billing-settings
- (2 pts) R3: Pod billing is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS create configmap CM --from-literal=GREETING=hello --from-literal=TIER=backend`
- `kubectl explain pod.spec.containers.envFrom`

</details>

---

## q08 - Expose billing with a ClusterIP Service (8 points)

- Topic: Service
- Type: create
- Namespace: `ckad-full-003-q08`
- Estimated time: 6 minutes

A Deployment `billing` (image `nginx:1.27`, label `app: billing`, 2 replicas,
container port `80`) already runs in namespace `ckad-full-003-q08`.

Create a `ClusterIP` Service `billing-svc` that:

- Selects the `billing` Pods.
- Listens on `port: 8080` and forwards to container `targetPort: 80`.

The Service must have at least one ready endpoint.

**Graded requirements**

- (2 pts) R1: Service billing-svc is type ClusterIP
- (3 pts) R2: Service billing-svc listens on port 8080 -> targetPort 80
- (3 pts) R3: Service billing-svc has at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS expose deploy APP --name=SVC --port=8080 --target-port=80`
- `kubectl -n NS get endpoints SVC`

</details>

---

## q09 - Repair the ledger-report CronJob schedule (6 points)

- Topic: CronJobs
- Type: troubleshoot
- Namespace: `ckad-full-003-q09`
- Estimated time: 6 minutes

CronJob `ledger-report` in namespace `ckad-full-003-q09` never fires. It has an
invalid 5-field schedule and is suspended.

- The intended schedule is every 5 minutes: `*/5 * * * *`.
- The CronJob must not be suspended (`suspend: false`).
- Keep the job template's container and command as-is.

**Graded requirements**

- (3 pts) R1: CronJob ledger-report schedule is '*/5 * * * *'
- (3 pts) R2: CronJob ledger-report is not suspended


<details><summary>Hints</summary>

- `kubectl -n NS get cronjob CJ -o yaml`
- `A valid cron schedule has 5 space-separated fields`

</details>

---

## q10 - Fix the shared volume in Pod reporting (5 points)

- Topic: Multi-container Pods
- Type: troubleshoot
- Namespace: `ckad-full-003-q10`
- Estimated time: 9 minutes

Pod `reporting` in namespace `ckad-full-003-q10` has a `writer` and a `reader`
container that share an `emptyDir`. The writer writes
`/data/message.txt`, but the reader mounts the shared volume at the
wrong path and can never read the file.

- Mount the shared volume in the `reader` container at `/data` (matching
  the writer) so both containers share the same directory.
- Recreate the Pod (Pods are immutable for this change).
- Both containers must end up Ready.

**Graded requirements**

- (2 pts) R1: reader container mounts the shared volume at /data
- (3 pts) R2: Pod reporting has both containers ready (2/2)


<details><summary>Hints</summary>

- `kubectl -n NS logs APP -c reader`
- `Both containers must mount the same volume at the same path`

</details>

---

## q11 - Tame the liveness probe for inventory (6 points)

- Topic: Probes
- Type: troubleshoot
- Namespace: `ckad-full-003-q11`
- Estimated time: 9 minutes

The Deployment `inventory` in namespace `ckad-full-003-q11` keeps restarting:
the liveness probe targets a path that returns 404 and is far too
aggressive (no initial delay, 2s period, failureThreshold 1).

- Fix the liveness probe so the container stays alive. The web server
  serves `/` on port `80`.
- Use a sane `initialDelaySeconds` (>=5) and `periodSeconds` (>=10).
- The Pod must run with **0 restarts** sustained.

**Graded requirements**

- (2 pts) R1: Liveness probe path is / (a path the server serves)
- (2 pts) R2: Deployment inventory is available
- (2 pts) R3: inventory Pods have 0 restarts


<details><summary>Hints</summary>

- `kubectl -n NS describe pod -l app=APP  # Liveness probe failed: HTTP 404`
- `kubectl explain deployment.spec.template.spec.containers.livenessProbe`

</details>

---

## q12 - Fix the PVC reference for orders (6 points)

- Topic: PVC
- Type: troubleshoot
- Namespace: `ckad-full-003-q12`
- Estimated time: 8 minutes

Pod `orders` in namespace `ckad-full-003-q12` is stuck `Pending`: it mounts
a PersistentVolumeClaim by a name that does not exist. The real claim is
`orders-data`.

- Fix the Pod's `persistentVolumeClaim.claimName` to reference `orders-data`.
- Recreate the Pod (the volume reference is immutable).
- The PVC must be `Bound` and the Pod must be `Running`.

> Requires a default StorageClass in the cluster (Docker Desktop / kind
> / minikube all provide one).

**Graded requirements**

- (2 pts) R1: Pod orders references PVC orders-data
- (2 pts) R2: PVC orders-data is Bound
- (2 pts) R3: Pod orders is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS describe pod APP  # persistentvolumeclaim not found`
- `kubectl -n NS get pvc`

</details>

---

## q13 - Fix the missing ConfigMap key for search (6 points)

- Topic: ConfigMap
- Type: troubleshoot
- Namespace: `ckad-full-003-q13`
- Estimated time: 7 minutes

Pod `search` in namespace `ckad-full-003-q13` will not start: it references
key `APP_MODE` from ConfigMap `search-config`, but that key does not exist
(`CreateContainerConfigError`).

- Add the key `APP_MODE` with value `production` to ConfigMap `search-config`.
- The existing key `LOG_LEVEL` must be preserved.
- The Pod must reach `Running` and stay ready.
- You may delete and recreate the Pod after fixing the ConfigMap.

**Graded requirements**

- (2 pts) R1: ConfigMap search-config has APP_MODE=production
- (2 pts) R2: ConfigMap search-config still has LOG_LEVEL=info
- (2 pts) R3: Pod search is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS describe pod APP  # CreateContainerConfigError`
- `kubectl -n NS edit configmap CM`

</details>

---

## q14 - Create the checkout-cleanup CronJob (6 points)

- Topic: CronJobs
- Type: create
- Namespace: `ckad-full-003-q14`
- Estimated time: 6 minutes

In namespace `ckad-full-003-q14`, create a CronJob `checkout-cleanup` that:

- Runs daily at 02:00 (`schedule: "0 2 * * *"`).
- Uses image `busybox:1.36`, container `cleanup`, command
  `["sh", "-c", "echo cleaning up old data"]`.
- Job pods use `restartPolicy: OnFailure`.

**Graded requirements**

- (2 pts) R1: CronJob checkout-cleanup schedule is '0 2 * * *'
- (2 pts) R2: Job template restartPolicy is OnFailure
- (2 pts) R3: CronJob checkout-cleanup container image is busybox:1.36


<details><summary>Hints</summary>

- `kubectl -n NS create cronjob CJ --image=busybox:1.36 --schedule="0 2 * * *" -- sh -c "echo cleaning up old data"`

</details>

---

## q15 - Fix the gateway Ingress backend (6 points)

- Topic: Ingress
- Type: troubleshoot
- Namespace: `ckad-full-003-q15`
- Estimated time: 8 minutes

Ingress `gateway-ing` in namespace `ckad-full-003-q15` routes host
`gateway.local` but points at a backend Service that does not exist and on the
wrong port.

- The backing Service is `gateway-svc` listening on port `80`.
- Fix the Ingress rule's backend `service.name` and `service.port.number`
  so `/` on host `gateway.local` reaches `gateway-svc:80`.
- Keep `pathType: Prefix` and `path: /`.

**Graded requirements**

- (2 pts) R1: Ingress backend service name is gateway-svc
- (2 pts) R2: Ingress backend service port is 80
- (2 pts) R3: Service gateway-svc exists with at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS describe ingress APP-ing`
- `kubectl -n NS get svc  # confirm the real backend name/port`

</details>

---


## Scoring

Run `bash grader.sh` to see `[PASS]`/`[FAIL]` per requirement and your final
`SCORE: N/100`. A score of 66 or higher passes. The reference answers are in
`solution.yaml` - only peek after attempting the exam.
