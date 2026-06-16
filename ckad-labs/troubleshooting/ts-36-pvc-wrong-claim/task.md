# TS-36: Pod references the wrong PVC name

| Field | Value |
|-------|-------|
| Topic | PVC / claim |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-pvc-claim` |

## Scenario

Requires a default StorageClass.

Pod `writer` is `Pending`: it mounts PVC `data`, but the real claim
is `app-data`. Fix the Pod's claimName to `app-data`. You may
recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod references PVC app-data
2. Pod `writer` is Running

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
