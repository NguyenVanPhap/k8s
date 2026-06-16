# TS-41: Pod-count quota blocks replicas

| Field | Value |
|-------|-------|
| Topic | General / ResourceQuota |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-quota-pods` |

## Scenario

A ResourceQuota caps pods at `1` in `ts-quota-pods`, but Deployment
`web` requests 3 replicas, so only 1 Pod runs. Scale the Deployment
to `1` replica so it is fully available within the quota.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` is scaled to 1 replica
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
