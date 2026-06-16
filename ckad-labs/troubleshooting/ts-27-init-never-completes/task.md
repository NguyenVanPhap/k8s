# TS-27: Pod stuck in Init (init never completes)

| Field | Value |
|-------|-------|
| Topic | Init / completion |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-init-stuck` |

## Scenario

Pod `app` is stuck `Init:0/1`: the init container's command fails
forever. Fix the init command so it completes (exit 0) and the Pod
becomes Ready. You may recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Init container completed (exit 0)
2. Pod `app` is Ready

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
