# TS-39: Pods rejected - ResourceQuota requires requests

| Field | Value |
|-------|-------|
| Topic | General / ResourceQuota |
| Track | Troubleshooting |
| Est. time | 13 min |
| Namespace | `ts-quota-requests` |

## Scenario

A ResourceQuota in `ts-quota-requests` requires every pod to set CPU
and memory requests. Deployment `web` sets none, so no Pods are
created. Add requests `cpu=50m, memory=64Mi` to the container so the
Deployment becomes available.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Container sets cpu=50m and memory=64Mi requests
2. Deployment `web` is available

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
