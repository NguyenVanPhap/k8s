# Liveness Probe (Intermediate): exec with thresholds

| Field | Value |
|-------|-------|
| Topic | Liveness Probe |
| Track | Concept |
| Level | Intermediate |
| Est. time | 8 min |
| Namespace | `lab-liveness-intermediate` |

## Scenario

In namespace `lab-liveness-intermediate`, create a Pod `health`
(image `busybox:1.36`, label `app=health`, command
`["sh","-c","touch /tmp/alive; sleep 3600"]`) with an `exec`
liveness probe running `test -f /tmp/alive`, with
`periodSeconds: 10`, `failureThreshold: 3`. It must stay up with 0
restarts.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Liveness probe uses exec `test -f /tmp/alive`
2. Liveness failureThreshold is 3
3. Pod `health` Running with 0 restarts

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
