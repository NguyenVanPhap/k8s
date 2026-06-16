# PVC (Beginner): Create and bind a claim

| Field | Value |
|-------|-------|
| Topic | PVC |
| Track | Concept |
| Level | Beginner |
| Est. time | 6 min |
| Namespace | `lab-pvc-beginner` |

## Scenario

Requires a default StorageClass (Docker Desktop / kind / minikube provide one).

In namespace `lab-pvc-beginner`, create a PersistentVolumeClaim
`data` requesting `128Mi` with `accessModes: [ReadWriteOnce]`
(use the default StorageClass). It must become `Bound`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. PVC `data` requests 128Mi ReadWriteOnce
2. PVC `data` is Bound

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
