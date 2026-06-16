# TS-23: Liveness probe uses the wrong port

| Field | Value |
|-------|-------|
| Topic | Probes / port |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-probe-port` |

## Scenario

Deployment `web` restarts because its liveness probe targets port
`8080`, but the container serves `80`. Fix the probe port to `80`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Liveness probe port is 80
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
