# TS-06: Deployment Pods Pending (impossible resource request)

| Field | Value |
|-------|-------|
| Topic | Deployment / resources |
| Track | Troubleshooting |
| Est. time | 12 min |
| Namespace | `ts-deploy-resources` |

## Scenario

Deployment `heavy` Pods are `Pending` - they request more memory
than any node has. Lower the memory request to `64Mi` (keep a
request set) so the Deployment schedules and becomes available.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Memory request is 64Mi
2. Deployment `heavy` is available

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
