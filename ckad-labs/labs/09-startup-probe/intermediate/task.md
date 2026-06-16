# Startup Probe (Intermediate): protect a slow starter

| Field | Value |
|-------|-------|
| Topic | Startup Probe |
| Track | Concept |
| Level | Intermediate |
| Est. time | 9 min |
| Namespace | `lab-startup-intermediate` |

## Scenario

In namespace `lab-startup-intermediate`, create a Pod `slow`
(image `busybox:1.36`, label `app=slow`) that takes ~15s to be ready.
Use command
`["sh","-c","sleep 15 && touch /tmp/up && sleep 3600"]` with:

- a startup `exec` probe `test -f /tmp/up`,
  `failureThreshold: 10`, `periodSeconds: 3`
- a liveness `exec` probe `test -f /tmp/up`, `periodSeconds: 10`

The Pod must stay up with 0 restarts (startup gates liveness).

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Startup probe checks /tmp/up
2. Liveness probe checks /tmp/up
3. Pod `slow` Running with 0 restarts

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
