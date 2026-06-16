# CKAD Simulator Exam full-002

> Auto-generated practice exam. Style mirrors the real CKAD: hands-on tasks
> only, no theory. Work entirely with `kubectl` against your cluster.

| Field | Value |
|-------|-------|
| Exam ID | `full-002` |
| Tasks | 15 |
| Total points | 100 |
| Pass mark | 66 / 100 |
| Time limit | 116 min (est.) |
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
| q01 | Deployment | troubleshoot | 8 | 8m | `ckad-full-002-q01` |
| q02 | Ingress | troubleshoot | 8 | 8m | `ckad-full-002-q02` |
| q03 | Deployment | create | 10 | 8m | `ckad-full-002-q03` |
| q04 | Probes | create | 8 | 9m | `ckad-full-002-q04` |
| q05 | PVC | troubleshoot | 8 | 8m | `ckad-full-002-q05` |
| q06 | Service | create | 7 | 6m | `ckad-full-002-q06` |
| q07 | ConfigMap | troubleshoot | 6 | 7m | `ckad-full-002-q07` |
| q08 | Jobs | troubleshoot | 5 | 7m | `ckad-full-002-q08` |
| q09 | PVC | create | 6 | 9m | `ckad-full-002-q09` |
| q10 | Service | troubleshoot | 7 | 8m | `ckad-full-002-q10` |
| q11 | Probes | troubleshoot | 6 | 9m | `ckad-full-002-q11` |
| q12 | Secret | create | 8 | 9m | `ckad-full-002-q12` |
| q13 | Deployment | troubleshoot | 5 | 7m | `ckad-full-002-q13` |
| q14 | CronJobs | troubleshoot | 4 | 6m | `ckad-full-002-q14` |
| q15 | Secret | troubleshoot | 4 | 7m | `ckad-full-002-q15` |


---

## q01 - Repair the stuck gateway Deployment (8 points)

- Topic: Deployment
- Type: troubleshoot
- Namespace: `ckad-full-002-q01`
- Estimated time: 8 minutes

The Deployment `gateway` in namespace `ckad-full-002-q01` was rolled out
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

## q02 - Fix the inventory Ingress backend (8 points)

- Topic: Ingress
- Type: troubleshoot
- Namespace: `ckad-full-002-q02`
- Estimated time: 8 minutes

Ingress `inventory-ing` in namespace `ckad-full-002-q02` routes host
`inventory.local` but points at a backend Service that does not exist and on the
wrong port.

- The backing Service is `inventory-svc` listening on port `80`.
- Fix the Ingress rule's backend `service.name` and `service.port.number`
  so `/` on host `inventory.local` reaches `inventory-svc:80`.
- Keep `pathType: Prefix` and `path: /`.

**Graded requirements**

- (3 pts) R1: Ingress backend service name is inventory-svc
- (3 pts) R2: Ingress backend service port is 80
- (2 pts) R3: Service inventory-svc exists with at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS describe ingress APP-ing`
- `kubectl -n NS get svc  # confirm the real backend name/port`

</details>

---

## q03 - Create the checkout Deployment (10 points)

- Topic: Deployment
- Type: create
- Namespace: `ckad-full-002-q03`
- Estimated time: 8 minutes

Create a Deployment named `checkout` in namespace `ckad-full-002-q03`.

- Image: `nginx:1.27`
- Replicas: `3`
- Container name: `web`, container port `80`
- Pod label: `app: checkout`
- Set resource requests `cpu=50m, memory=64Mi` and limits
  `cpu=200m, memory=128Mi` on the container.

The Deployment must become fully available.

**Graded requirements**

- (2 pts) R1: Deployment checkout exists with image nginx:1.27
- (2 pts) R2: Deployment checkout declares replicas: 3
- (3 pts) R3: Container requests cpu=50m and memory=64Mi
- (3 pts) R4: Deployment checkout is fully available


<details><summary>Hints</summary>

- `kubectl -n NS create deploy APP --image=IMAGE --replicas=N --dry-run=client -o yaml`
- `kubectl explain deployment.spec.template.spec.containers.resources`

</details>

---

## q04 - Add readiness and liveness probes to catalog (8 points)

- Topic: Probes
- Type: create
- Namespace: `ckad-full-002-q04`
- Estimated time: 9 minutes

Create a Deployment `catalog` (image `nginx:1.27`, container `web`, port
`80`, 1 replica, label `app: catalog`) in namespace `ckad-full-002-q04` with:

- A **readiness** probe: HTTP GET `/` on port `80`,
  `initialDelaySeconds: 3`, `periodSeconds: 5`.
- A **liveness** probe: TCP socket on port `80`,
  `initialDelaySeconds: 10`, `periodSeconds: 15`.

The Deployment must become available.

**Graded requirements**

- (3 pts) R1: Readiness probe is HTTP GET / on port 80
- (3 pts) R2: Liveness probe is a TCP socket on port 80
- (2 pts) R3: Deployment catalog is available


<details><summary>Hints</summary>

- `kubectl explain deployment.spec.template.spec.containers.readinessProbe`
- `Build the Deployment with --dry-run=client -o yaml then add probes`

</details>

---

## q05 - Fix the PVC reference for shipping (8 points)

- Topic: PVC
- Type: troubleshoot
- Namespace: `ckad-full-002-q05`
- Estimated time: 8 minutes

Pod `shipping` in namespace `ckad-full-002-q05` is stuck `Pending`: it mounts
a PersistentVolumeClaim by a name that does not exist. The real claim is
`shipping-data`.

- Fix the Pod's `persistentVolumeClaim.claimName` to reference `shipping-data`.
- Recreate the Pod (the volume reference is immutable).
- The PVC must be `Bound` and the Pod must be `Running`.

> Requires a default StorageClass in the cluster (Docker Desktop / kind
> / minikube all provide one).

**Graded requirements**

- (3 pts) R1: Pod shipping references PVC shipping-data
- (3 pts) R2: PVC shipping-data is Bound
- (2 pts) R3: Pod shipping is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS describe pod APP  # persistentvolumeclaim not found`
- `kubectl -n NS get pvc`

</details>

---

## q06 - Expose checkout with a ClusterIP Service (7 points)

- Topic: Service
- Type: create
- Namespace: `ckad-full-002-q06`
- Estimated time: 6 minutes

A Deployment `checkout` (image `nginx:1.27`, label `app: checkout`, 2 replicas,
container port `80`) already runs in namespace `ckad-full-002-q06`.

Create a `ClusterIP` Service `checkout-svc` that:

- Selects the `checkout` Pods.
- Listens on `port: 8080` and forwards to container `targetPort: 80`.

The Service must have at least one ready endpoint.

**Graded requirements**

- (2 pts) R1: Service checkout-svc is type ClusterIP
- (3 pts) R2: Service checkout-svc listens on port 8080 -> targetPort 80
- (2 pts) R3: Service checkout-svc has at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS expose deploy APP --name=SVC --port=8080 --target-port=80`
- `kubectl -n NS get endpoints SVC`

</details>

---

## q07 - Fix the missing ConfigMap key for payments (6 points)

- Topic: ConfigMap
- Type: troubleshoot
- Namespace: `ckad-full-002-q07`
- Estimated time: 7 minutes

Pod `payments` in namespace `ckad-full-002-q07` will not start: it references
key `APP_MODE` from ConfigMap `payments-config`, but that key does not exist
(`CreateContainerConfigError`).

- Add the key `APP_MODE` with value `production` to ConfigMap `payments-config`.
- The existing key `LOG_LEVEL` must be preserved.
- The Pod must reach `Running` and stay ready.
- You may delete and recreate the Pod after fixing the ConfigMap.

**Graded requirements**

- (2 pts) R1: ConfigMap payments-config has APP_MODE=production
- (2 pts) R2: ConfigMap payments-config still has LOG_LEVEL=info
- (2 pts) R3: Pod payments is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS describe pod APP  # CreateContainerConfigError`
- `kubectl -n NS edit configmap CM`

</details>

---

## q08 - Make the reporting-migrate Job complete (5 points)

- Topic: Jobs
- Type: troubleshoot
- Namespace: `ckad-full-002-q08`
- Estimated time: 7 minutes

Job `reporting-migrate` in namespace `ckad-full-002-q08` never completes: the
container command exits non-zero and the Job exhausts its backoff limit.

- The migration command should succeed. Replace the failing command with
  one that prints `migration complete` and exits `0`.
- Jobs are immutable in many fields, so delete and recreate `reporting-migrate`
  after fixing it.
- The Job must reach **Complete** (one successful completion).

**Graded requirements**

- (3 pts) R1: Job reporting-migrate reports Complete
- (2 pts) R2: Job reporting-migrate has 1 succeeded pod


<details><summary>Hints</summary>

- `kubectl -n NS get job JOB -o wide`
- `kubectl -n NS logs job/JOB`
- `kubectl -n NS delete job JOB  # then re-apply fixed manifest`

</details>

---

## q09 - Create a PVC and mount it in inventory (6 points)

- Topic: PVC
- Type: create
- Namespace: `ckad-full-002-q09`
- Estimated time: 9 minutes

In namespace `ckad-full-002-q09`:

1. Create a PersistentVolumeClaim `inventory-pvc` requesting `256Mi` with access
   mode `ReadWriteOnce` (use the default StorageClass).
2. Create a Pod `inventory` (image `busybox:1.36`, container `app`) that
   mounts `inventory-pvc` at `/srv` and writes a file there. Use command
   `["sh", "-c", "echo persisted > /srv/data.txt; sleep 3600"]`.

The PVC must be `Bound` and the Pod `Running`.

**Graded requirements**

- (2 pts) R1: PVC inventory-pvc requests 256Mi ReadWriteOnce
- (2 pts) R2: PVC inventory-pvc is Bound
- (2 pts) R3: Pod inventory mounts inventory-pvc at /srv and is Running


<details><summary>Hints</summary>

- `kubectl explain pvc.spec`
- `kubectl -n NS get pvc  # phase should become Bound`

</details>

---

## q10 - Restore endpoints for Service ledger-svc (7 points)

- Topic: Service
- Type: troubleshoot
- Namespace: `ckad-full-002-q10`
- Estimated time: 8 minutes

Service `ledger-svc` in namespace `ckad-full-002-q10` has **no endpoints**, so
traffic never reaches the `ledger` Pods.

- Find why the Service selects no Pods and why the target port is wrong.
- Fix the Service so it selects the `ledger` Pods (`app: ledger`) and
  forwards `port: 80` to the container's `targetPort: 80`.
- The Service must list at least one ready endpoint.

**Graded requirements**

- (2 pts) R1: Service ledger-svc selector is app=ledger
- (2 pts) R2: Service ledger-svc targetPort is 80
- (3 pts) R3: Service ledger-svc has at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS get endpoints SVC`
- `kubectl -n NS describe svc SVC  # compare selector to pod labels`

</details>

---

## q11 - Tame the liveness probe for billing (6 points)

- Topic: Probes
- Type: troubleshoot
- Namespace: `ckad-full-002-q11`
- Estimated time: 9 minutes

The Deployment `billing` in namespace `ckad-full-002-q11` keeps restarting:
the liveness probe targets a path that returns 404 and is far too
aggressive (no initial delay, 2s period, failureThreshold 1).

- Fix the liveness probe so the container stays alive. The web server
  serves `/` on port `80`.
- Use a sane `initialDelaySeconds` (>=5) and `periodSeconds` (>=10).
- The Pod must run with **0 restarts** sustained.

**Graded requirements**

- (2 pts) R1: Liveness probe path is / (a path the server serves)
- (2 pts) R2: Deployment billing is available
- (2 pts) R3: billing Pods have 0 restarts


<details><summary>Hints</summary>

- `kubectl -n NS describe pod -l app=APP  # Liveness probe failed: HTTP 404`
- `kubectl explain deployment.spec.template.spec.containers.livenessProbe`

</details>

---

## q12 - Mount a Secret as a volume in orders (8 points)

- Topic: Secret
- Type: create
- Namespace: `ckad-full-002-q12`
- Estimated time: 9 minutes

In namespace `ckad-full-002-q12`:

1. Create an Opaque Secret `orders-tls-meta` containing key `api-token` with value
   `abc123token`.
2. Create a Pod `orders` (image `busybox:1.36`, container `app`) that
   mounts the Secret as a volume at `/etc/secret` (read-only). Use
   command `["sh", "-c", "cat /etc/secret/api-token; sleep 3600"]`.

The Pod must be `Running`.

**Graded requirements**

- (2 pts) R1: Secret orders-tls-meta contains key api-token
- (2 pts) R2: Pod orders mounts the secret volume at /etc/secret
- (2 pts) R3: Pod orders volume sources Secret orders-tls-meta
- (2 pts) R4: Pod orders is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS create secret generic SEC --from-literal=api-token=abc123token`
- `kubectl explain pod.spec.volumes.secret`

</details>

---

## q13 - Fix the ledger Deployment selector mismatch (5 points)

- Topic: Deployment
- Type: troubleshoot
- Namespace: `ckad-full-002-q13`
- Estimated time: 7 minutes

The Deployment `ledger` in namespace `ckad-full-002-q13` was applied but
the API server rejected it / it does not progress because the Pod
template labels do not match the Deployment's `selector.matchLabels`.

- Align the Pod template labels with the selector (`app: ledger`).
- The Deployment must reach **2** ready replicas.
- Keep the selector as `app: ledger`.

**Graded requirements**

- (2 pts) R1: Pod template label app=ledger matches the selector
- (3 pts) R2: Deployment ledger has 2 ready replicas


<details><summary>Hints</summary>

- `kubectl -n NS get deploy APP -o yaml | less`
- `Compare spec.selector.matchLabels with spec.template.metadata.labels`

</details>

---

## q14 - Repair the shipping-report CronJob schedule (4 points)

- Topic: CronJobs
- Type: troubleshoot
- Namespace: `ckad-full-002-q14`
- Estimated time: 6 minutes

CronJob `shipping-report` in namespace `ckad-full-002-q14` never fires. It has an
invalid 5-field schedule and is suspended.

- The intended schedule is every 5 minutes: `*/5 * * * *`.
- The CronJob must not be suspended (`suspend: false`).
- Keep the job template's container and command as-is.

**Graded requirements**

- (2 pts) R1: CronJob shipping-report schedule is '*/5 * * * *'
- (2 pts) R2: CronJob shipping-report is not suspended


<details><summary>Hints</summary>

- `kubectl -n NS get cronjob CJ -o yaml`
- `A valid cron schedule has 5 space-separated fields`

</details>

---

## q15 - Fix the Secret key reference for gateway (4 points)

- Topic: Secret
- Type: troubleshoot
- Namespace: `ckad-full-002-q15`
- Estimated time: 7 minutes

Pod `gateway` in namespace `ckad-full-002-q15` fails to start. It injects an
env var from Secret `gateway-db`, but references a key that does not exist in
the Secret.

- Inspect the Secret keys and the Pod's `secretKeyRef`.
- Make the Pod reference the correct existing key so `DB_PASSWORD` is
  populated and the Pod runs.
- Do **not** change the Secret's data; fix the reference.
- You may delete and recreate the Pod.

**Graded requirements**

- (2 pts) R1: Pod gateway secretKeyRef key is DB_PASSWORD
- (2 pts) R2: Pod gateway is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS get secret SEC -o jsonpath='{.data}'; echo`
- `kubectl -n NS describe pod APP`

</details>

---


## Scoring

Run `bash grader.sh` to see `[PASS]`/`[FAIL]` per requirement and your final
`SCORE: N/100`. A score of 66 or higher passes. The reference answers are in
`solution.yaml` - only peek after attempting the exam.
