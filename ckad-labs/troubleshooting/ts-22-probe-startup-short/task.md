# TS-22: Startup probe budget too short

| Field | Value |
|-------|-------|
| Topic | Probes / startup |
| Track | Troubleshooting |
| Est. time | 12 min |
| Namespace | `ts-probe-startup` |

## Scenario

Pod `slow` (takes ~12s to start) is being killed before it is ready:
its startup probe has `failureThreshold: 1`, `periodSeconds: 1`.
Increase the startup budget (e.g. failureThreshold 20,
periodSeconds 2) so the Pod stabilises with 0 restarts.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Startup failureThreshold is at least 10
2. Pod `slow` Running with 0 restarts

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
