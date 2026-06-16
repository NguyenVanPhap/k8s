# Liveness Probe (Advanced): TCP liveness on a Deployment

| Field | Value |
|-------|-------|
| Topic | Liveness Probe |
| Track | Concept |
| Level | Advanced |
| Est. time | 9 min |
| Namespace | `lab-liveness-advanced` |

## Scenario

In namespace `lab-liveness-advanced`, create a Deployment `web`
(image `nginx:1.27`, 2 replicas, label `app=web`, port 80) with a
**TCP** liveness probe on port `80`, `initialDelaySeconds: 10`,
`periodSeconds: 15`. The Deployment must be available with 0
restarts.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` has a TCP liveness probe on port 80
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
