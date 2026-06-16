# TS-02: Pod in CrashLoopBackOff

| Field | Value |
|-------|-------|
| Topic | Pod / crashloop |
| Track | Troubleshooting |
| Est. time | 12 min |
| Namespace | `ts-pod-crashloop` |

## Scenario

Pod `worker` keeps restarting. Use logs and describe to find why,
then fix the command so the container stays up (it should run a
long-lived process). Keep name `worker`, label `app=worker`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `worker` is Running
2. Pod `worker` has 0 restarts (stable)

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
