# TS-20: Liveness probe too aggressive (restarts)

| Field | Value |
|-------|-------|
| Topic | Probes / liveness |
| Track | Troubleshooting |
| Est. time | 12 min |
| Namespace | `ts-probe-liveness` |

## Scenario

Deployment `web` keeps restarting: the liveness probe hits a 404
path with no initial delay and a 1s period. Point it at `/` and use
sane timings (initialDelaySeconds >= 5, periodSeconds >= 10) so the
Pods are stable with 0 restarts.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Liveness path is /
2. Deployment `web` is available
3. `web` Pods have 0 restarts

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
