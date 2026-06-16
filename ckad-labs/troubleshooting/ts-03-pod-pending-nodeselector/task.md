# TS-03: Pod Pending due to nodeSelector

| Field | Value |
|-------|-------|
| Topic | Pod / scheduling |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-pod-pending` |

## Scenario

Pod `app` is stuck `Pending` and never schedules. Find out why
(`kubectl describe pod` shows scheduling events), then make it
schedulable. Keep name `app`, label `app=app`. Do not add nodes or
labels to nodes - fix the Pod spec.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `app` has no impossible nodeSelector
2. Pod `app` is Running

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
