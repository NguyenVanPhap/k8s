# TS-40: Container exceeds LimitRange maximum

| Field | Value |
|-------|-------|
| Topic | General / LimitRange |
| Track | Troubleshooting |
| Est. time | 12 min |
| Namespace | `ts-limitrange` |

## Scenario

A LimitRange caps container CPU limits at `200m` in
`ts-limitrange`. Deployment `web` sets `cpu` limit `2`, so its Pods
are rejected. Lower the CPU limit to `100m` so the Deployment
becomes available.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Container CPU limit is 100m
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
