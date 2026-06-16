# Readiness Probe (Intermediate): exec readiness gate

| Field | Value |
|-------|-------|
| Topic | Readiness Probe |
| Track | Concept |
| Level | Intermediate |
| Est. time | 8 min |
| Namespace | `lab-readiness-intermediate` |

## Scenario

In namespace `lab-readiness-intermediate`, create a Pod `gate`
(image `nginx:1.27`, label `app=gate`) whose readiness depends on a
file: an `exec` readiness probe runs
`cat /tmp/ready`, with `periodSeconds: 5`. The Pod's container
should create `/tmp/ready` after 5 seconds using
`command: ["sh","-c","sleep 5 && touch /tmp/ready && nginx -g 'daemon off;'"]`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Readiness probe uses exec `cat /tmp/ready`
2. Pod `gate` eventually becomes Ready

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
