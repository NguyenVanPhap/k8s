# TS-38: Deployment references a missing PVC

| Field | Value |
|-------|-------|
| Topic | PVC / deployment |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-pvc-deploy` |

## Scenario

Requires a default StorageClass.

Deployment `keeper` Pods are `Pending`: the template mounts PVC
`state-pvc`, but the claim is named `state`. Fix the claimName to
`state`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment references PVC state
2. Deployment `keeper` is available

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
