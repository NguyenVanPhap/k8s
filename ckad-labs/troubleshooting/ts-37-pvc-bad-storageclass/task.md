# TS-37: PVC stays Pending (bad storageClassName)

| Field | Value |
|-------|-------|
| Topic | PVC / storageClass |
| Track | Troubleshooting |
| Est. time | 12 min |
| Namespace | `ts-pvc-sc` |

## Scenario

Requires a default StorageClass.

PVC `data` is stuck `Pending` because it requests a non-existent
StorageClass `fast-nope`. Recreate the PVC without a
`storageClassName` (so it uses the default) and request `128Mi`
ReadWriteOnce. It must become `Bound`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. PVC `data` is Bound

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
