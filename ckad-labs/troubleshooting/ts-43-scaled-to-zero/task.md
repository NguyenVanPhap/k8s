# TS-43: Deployment scaled to zero

| Field | Value |
|-------|-------|
| Topic | General / scale |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-scaled-zero` |

## Scenario

Users report `web` is down. The Deployment exists but was scaled to
`0` replicas, so there are no Pods. Scale it back up to `2` replicas
so it is available.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` has 2 replicas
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
