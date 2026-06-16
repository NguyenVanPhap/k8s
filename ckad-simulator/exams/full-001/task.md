# CKAD Simulator Exam full-001

> Auto-generated practice exam. Style mirrors the real CKAD: hands-on tasks
> only, no theory. Work entirely with `kubectl` against your cluster.

| Field | Value |
|-------|-------|
| Exam ID | `full-001` |
| Tasks | 15 |
| Total points | 100 |
| Pass mark | 66 / 100 |
| Time limit | 113 min (est.) |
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
| q01 | Secret | troubleshoot | 6 | 7m | `ckad-full-001-q01` |
| q02 | CronJobs | troubleshoot | 6 | 6m | `ckad-full-001-q02` |
| q03 | Service | troubleshoot | 8 | 8m | `ckad-full-001-q03` |
| q04 | Ingress | troubleshoot | 8 | 8m | `ckad-full-001-q04` |
| q05 | Service | create | 8 | 6m | `ckad-full-001-q05` |
| q06 | Jobs | create | 8 | 8m | `ckad-full-001-q06` |
| q07 | PVC | troubleshoot | 7 | 8m | `ckad-full-001-q07` |
| q08 | Ingress | create | 6 | 8m | `ckad-full-001-q08` |
| q09 | Deployment | troubleshoot | 7 | 8m | `ckad-full-001-q09` |
| q10 | CronJobs | create | 6 | 6m | `ckad-full-001-q10` |
| q11 | Deployment | create | 8 | 8m | `ckad-full-001-q11` |
| q12 | Multi-container Pods | troubleshoot | 5 | 9m | `ckad-full-001-q12` |
| q13 | Probes | troubleshoot | 6 | 9m | `ckad-full-001-q13` |
| q14 | Deployment | troubleshoot | 5 | 7m | `ckad-full-001-q14` |
| q15 | ConfigMap | troubleshoot | 6 | 7m | `ckad-full-001-q15` |


---

## q01 - Fix the Secret key reference for gateway (6 points)

- Topic: Secret
- Type: troubleshoot
- Namespace: `ckad-full-001-q01`
- Estimated time: 7 minutes

Pod `gateway` in namespace `ckad-full-001-q01` fails to start. It injects an
env var from Secret `gateway-db`, but references a key that does not exist in
the Secret.

- Inspect the Secret keys and the Pod's `secretKeyRef`.
- Make the Pod reference the correct existing key so `DB_PASSWORD` is
  populated and the Pod runs.
- Do **not** change the Secret's data; fix the reference.
- You may delete and recreate the Pod.

**Graded requirements**

- (3 pts) R1: Pod gateway secretKeyRef key is DB_PASSWORD
- (3 pts) R2: Pod gateway is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS get secret SEC -o jsonpath='{.data}'; echo`
- `kubectl -n NS describe pod APP`

</details>

---

## q02 - Repair the notifier-report CronJob schedule (6 points)

- Topic: CronJobs
- Type: troubleshoot
- Namespace: `ckad-full-001-q02`
- Estimated time: 6 minutes

CronJob `notifier-report` in namespace `ckad-full-001-q02` never fires. It has an
invalid 5-field schedule and is suspended.

- The intended schedule is every 5 minutes: `*/5 * * * *`.
- The CronJob must not be suspended (`suspend: false`).
- Keep the job template's container and command as-is.

**Graded requirements**

- (3 pts) R1: CronJob notifier-report schedule is '*/5 * * * *'
- (3 pts) R2: CronJob notifier-report is not suspended


<details><summary>Hints</summary>

- `kubectl -n NS get cronjob CJ -o yaml`
- `A valid cron schedule has 5 space-separated fields`

</details>

---

## q03 - Restore endpoints for Service profile-svc (8 points)

- Topic: Service
- Type: troubleshoot
- Namespace: `ckad-full-001-q03`
- Estimated time: 8 minutes

Service `profile-svc` in namespace `ckad-full-001-q03` has **no endpoints**, so
traffic never reaches the `profile` Pods.

- Find why the Service selects no Pods and why the target port is wrong.
- Fix the Service so it selects the `profile` Pods (`app: profile`) and
  forwards `port: 80` to the container's `targetPort: 80`.
- The Service must list at least one ready endpoint.

**Graded requirements**

- (3 pts) R1: Service profile-svc selector is app=profile
- (2 pts) R2: Service profile-svc targetPort is 80
- (3 pts) R3: Service profile-svc has at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS get endpoints SVC`
- `kubectl -n NS describe svc SVC  # compare selector to pod labels`

</details>

---

## q04 - Fix the search Ingress backend (8 points)

- Topic: Ingress
- Type: troubleshoot
- Namespace: `ckad-full-001-q04`
- Estimated time: 8 minutes

Ingress `search-ing` in namespace `ckad-full-001-q04` routes host
`search.local` but points at a backend Service that does not exist and on the
wrong port.

- The backing Service is `search-svc` listening on port `80`.
- Fix the Ingress rule's backend `service.name` and `service.port.number`
  so `/` on host `search.local` reaches `search-svc:80`.
- Keep `pathType: Prefix` and `path: /`.

**Graded requirements**

- (3 pts) R1: Ingress backend service name is search-svc
- (3 pts) R2: Ingress backend service port is 80
- (2 pts) R3: Service search-svc exists with at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS describe ingress APP-ing`
- `kubectl -n NS get svc  # confirm the real backend name/port`

</details>

---

## q05 - Expose checkout with a ClusterIP Service (8 points)

- Topic: Service
- Type: create
- Namespace: `ckad-full-001-q05`
- Estimated time: 6 minutes

A Deployment `checkout` (image `httpd:2.4`, label `app: checkout`, 2 replicas,
container port `80`) already runs in namespace `ckad-full-001-q05`.

Create a `ClusterIP` Service `checkout-svc` that:

- Selects the `checkout` Pods.
- Listens on `port: 8080` and forwards to container `targetPort: 80`.

The Service must have at least one ready endpoint.

**Graded requirements**

- (2 pts) R1: Service checkout-svc is type ClusterIP
- (3 pts) R2: Service checkout-svc listens on port 8080 -> targetPort 80
- (3 pts) R3: Service checkout-svc has at least one endpoint


<details><summary>Hints</summary>

- `kubectl -n NS expose deploy APP --name=SVC --port=8080 --target-port=80`
- `kubectl -n NS get endpoints SVC`

</details>

---

## q06 - Create a parallel batch Job orders-batch (8 points)

- Topic: Jobs
- Type: create
- Namespace: `ckad-full-001-q06`
- Estimated time: 8 minutes

In namespace `ckad-full-001-q06`, create a Job `orders-batch` that runs a batch
workload:

- Image `busybox:1.36`, container `worker`, command
  `["sh", "-c", "echo processing; sleep 3"]`.
- `completions: 4`
- `parallelism: 2`
- `restartPolicy: Never`

The Job must run to **Complete**.

**Graded requirements**

- (3 pts) R1: Job orders-batch has completions=4 and parallelism=2
- (2 pts) R2: Job orders-batch restartPolicy is Never
- (3 pts) R3: Job orders-batch reports Complete


<details><summary>Hints</summary>

- `kubectl -n NS create job JOB --image=busybox:1.36 --dry-run=client -o yaml`
- `Add spec.completions / spec.parallelism manually`

</details>

---

## q07 - Fix the PVC reference for inventory (7 points)

- Topic: PVC
- Type: troubleshoot
- Namespace: `ckad-full-001-q07`
- Estimated time: 8 minutes

Pod `inventory` in namespace `ckad-full-001-q07` is stuck `Pending`: it mounts
a PersistentVolumeClaim by a name that does not exist. The real claim is
`inventory-data`.

- Fix the Pod's `persistentVolumeClaim.claimName` to reference `inventory-data`.
- Recreate the Pod (the volume reference is immutable).
- The PVC must be `Bound` and the Pod must be `Running`.

> Requires a default StorageClass in the cluster (Docker Desktop / kind
> / minikube all provide one).

**Graded requirements**

- (3 pts) R1: Pod inventory references PVC inventory-data
- (2 pts) R2: PVC inventory-data is Bound
- (2 pts) R3: Pod inventory is Running and ready


<details><summary>Hints</summary>

- `kubectl -n NS describe pod APP  # persistentvolumeclaim not found`
- `kubectl -n NS get pvc`

</details>

---

## q08 - Create an Ingress for payments (6 points)

- Topic: Ingress
- Type: create
- Namespace: `ckad-full-001-q08`
- Estimated time: 8 minutes

A Deployment `payments` and Service `payments-svc` (port `80`) already run in
namespace `ckad-full-001-q08`.

Create an Ingress `payments-ing` that routes:

- Host: `payments.example.com`
- Path: `/app` with `pathType: Prefix`
- Backend: Service `payments-svc` on port `80`

**Graded requirements**

- (2 pts) R1: Ingress payments-ing host is payments.example.com
- (2 pts) R2: Ingress path is /app with pathType Prefix
- (2 pts) R3: Ingress backend is payments-svc:80


<details><summary>Hints</summary>

- `kubectl -n NS create ingress APP-ing --rule='HOST/app*=SVC:80' --dry-run=client -o yaml`
- `kubectl explain ingress.spec.rules.http.paths`

</details>

---

## q09 - Repair the stuck gateway Deployment (7 points)

- Topic: Deployment
- Type: troubleshoot
- Namespace: `ckad-full-001-q09`
- Estimated time: 8 minutes

The Deployment `gateway` in namespace `ckad-full-001-q09` was rolled out
with a bad image reference and is stuck: no Pods become ready.

- Investigate the rollout (`kubectl rollout status`, `describe`, events).
- Correct the container image so the Deployment becomes fully available
  with **3** ready replicas.
- Do **not** change the replica count, labels, or the container name.

The image should be a valid, pullable tag of the same image family
(`nginx:1.27`).

**Graded requirements**

- (3 pts) R1: Deployment gateway has 3 ready replicas
- (2 pts) R2: Deployment gateway uses image nginx:1.27
- (2 pts) R3: Deployment gateway still declares replicas: 3


<details><summary>Hints</summary>

- `kubectl -n NS rollout status deploy/APP`
- `kubectl -n NS get pods  # look for ImagePullBackOff / ErrImagePull`
- `kubectl -n NS set image deploy/APP web=IMAGE`

</details>

---

## q10 - Create the auth-cleanup CronJob (6 points)

- Topic: CronJobs
- Type: create
- Namespace: `ckad-full-001-q10`
- Estimated time: 6 minutes

In namespace `ckad-full-001-q10`, create a CronJob `auth-cleanup` that:

- Runs daily at 02:00 (`schedule: "0 2 * * *"`).
- Uses image `busybox:1.36`, container `cleanup`, command
  `["sh", "-c", "echo cleaning up old data"]`.
- Job pods use `restartPolicy: OnFailure`.

**Graded requirements**

- (2 pts) R1: CronJob auth-cleanup schedule is '0 2 * * *'
- (2 pts) R2: Job template restartPolicy is OnFailure
- (2 pts) R3: CronJob auth-cleanup container image is busybox:1.36


<details><summary>Hints</summary>

- `kubectl -n NS create cronjob CJ --image=busybox:1.36 --schedule="0 2 * * *" -- sh -c "echo cleaning up old data"`

</details>

---

## q11 - Create the payments Deployment (8 points)

- Topic: Deployment
- Type: create
- Namespace: `ckad-full-001-q11`
- Estimated time: 8 minutes

Create a Deployment named `payments` in namespace `ckad-full-001-q11`.

- Image: `httpd:2.4`
- Replicas: `4`
- Container name: `web`, container port `80`
- Pod label: `app: payments`
- Set resource requests `cpu=50m, memory=64Mi` and limits
  `cpu=200m, memory=128Mi` on the container.

The Deployment must become fully available.

**Graded requirements**

- (2 pts) R1: Deployment payments exists with image httpd:2.4
- (2 pts) R2: Deployment payments declares replicas: 4
- (2 pts) R3: Container requests cpu=50m and memory=64Mi
- (2 pts) R4: Deployment payments is fully available


<details><summary>Hints</summary>

- `kubectl -n NS create deploy APP --image=IMAGE --replicas=N --dry-run=client -o yaml`
- `kubectl explain deployment.spec.template.spec.containers.resources`

</details>

---

## q12 - Fix the shared volume in Pod reporting (5 points)

- Topic: Multi-container Pods
- Type: troubleshoot
- Namespace: `ckad-full-001-q12`
- Estimated time: 9 minutes

Pod `reporting` in namespace `ckad-full-001-q12` has a `writer` and a `reader`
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

## q13 - Tame the liveness probe for gateway (6 points)

- Topic: Probes
- Type: troubleshoot
- Namespace: `ckad-full-001-q13`
- Estimated time: 9 minutes

The Deployment `gateway` in namespace `ckad-full-001-q13` keeps restarting:
the liveness probe targets a path that returns 404 and is far too
aggressive (no initial delay, 2s period, failureThreshold 1).

- Fix the liveness probe so the container stays alive. The web server
  serves `/` on port `80`.
- Use a sane `initialDelaySeconds` (>=5) and `periodSeconds` (>=10).
- The Pod must run with **0 restarts** sustained.

**Graded requirements**

- (2 pts) R1: Liveness probe path is / (a path the server serves)
- (2 pts) R2: Deployment gateway is available
- (2 pts) R3: gateway Pods have 0 restarts


<details><summary>Hints</summary>

- `kubectl -n NS describe pod -l app=APP  # Liveness probe failed: HTTP 404`
- `kubectl explain deployment.spec.template.spec.containers.livenessProbe`

</details>

---

## q14 - Fix the notifier Deployment selector mismatch (5 points)

- Topic: Deployment
- Type: troubleshoot
- Namespace: `ckad-full-001-q14`
- Estimated time: 7 minutes

The Deployment `notifier` in namespace `ckad-full-001-q14` was applied but
the API server rejected it / it does not progress because the Pod
template labels do not match the Deployment's `selector.matchLabels`.

- Align the Pod template labels with the selector (`app: notifier`).
- The Deployment must reach **2** ready replicas.
- Keep the selector as `app: notifier`.

**Graded requirements**

- (2 pts) R1: Pod template label app=notifier matches the selector
- (3 pts) R2: Deployment notifier has 2 ready replicas


<details><summary>Hints</summary>

- `kubectl -n NS get deploy APP -o yaml | less`
- `Compare spec.selector.matchLabels with spec.template.metadata.labels`

</details>

---

## q15 - Fix the missing ConfigMap key for payments (6 points)

- Topic: ConfigMap
- Type: troubleshoot
- Namespace: `ckad-full-001-q15`
- Estimated time: 7 minutes

Pod `payments` in namespace `ckad-full-001-q15` will not start: it references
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


## Scoring

Run `bash grader.sh` to see `[PASS]`/`[FAIL]` per requirement and your final
`SCORE: N/100`. A score of 66 or higher passes. The reference answers are in
`solution.yaml` - only peek after attempting the exam.
