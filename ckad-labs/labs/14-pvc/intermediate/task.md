# PVC (Intermediate): Mount a claim in a Pod

| Field | Value |
|-------|-------|
| Topic | PVC |
| Track | Concept |
| Level | Intermediate |
| Est. time | 8 min |
| Namespace | `lab-pvc-intermediate` |

## Scenario

Requires a default StorageClass (Docker Desktop / kind / minikube provide one).

In namespace `lab-pvc-intermediate`:

1. Create a PVC `data` (`256Mi`, `ReadWriteOnce`).
2. Create a Pod `writer` (image `busybox:1.36`, command
   `["sh","-c","echo hi > /srv/out.txt; sleep 3600"]`) that mounts
   the PVC at `/srv`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. PVC `data` is Bound
2. Pod `writer` mounts PVC data at /srv
3. Pod `writer` is Running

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
