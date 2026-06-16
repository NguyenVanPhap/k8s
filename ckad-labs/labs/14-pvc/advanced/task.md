# PVC (Advanced): Persisted data survives Pod restart

| Field | Value |
|-------|-------|
| Topic | PVC |
| Track | Concept |
| Level | Advanced |
| Est. time | 10 min |
| Namespace | `lab-pvc-advanced` |

## Scenario

Requires a default StorageClass (Docker Desktop / kind / minikube provide one).

In namespace `lab-pvc-advanced`:

1. Create a PVC `state` (`256Mi`, `ReadWriteOnce`).
2. Create a Deployment `keeper` (1 replica, image `busybox:1.36`,
   container `keeper`, command
   `["sh","-c","echo persisted >> /data/log.txt; sleep 3600"]`,
   label `app=keeper`) that mounts PVC `state` at `/data`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. PVC `state` is Bound
2. Deployment `keeper` mounts PVC state at /data
3. Deployment `keeper` is available

## Grading

```bash
bash grader.sh
```

The grader prints `[PASS]`/`[FAIL]` per requirement and a final `LAB RESULT`. All requirements must pass.

When finished:

```bash
bash setup.sh --clean
```

Stuck? See [hints.md](./hints.md). Reference: [solution.yaml](./solution.yaml).
