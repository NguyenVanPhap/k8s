# TS-01: Pod stuck in ImagePullBackOff

| Field | Value |
|-------|-------|
| Topic | Pod / image |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-pod-imagepull` |

## Scenario

Pod `web` will not start. Investigate with `kubectl describe pod`
and `kubectl get events`, then fix the cause so the Pod runs.
Keep the name `web` and label `app=web`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `web` uses a valid pullable image
2. Pod `web` is Running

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
