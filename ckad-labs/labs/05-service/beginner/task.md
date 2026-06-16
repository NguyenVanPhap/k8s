# Service (Beginner): Expose a Deployment with ClusterIP

| Field | Value |
|-------|-------|
| Topic | Service |
| Track | Concept |
| Level | Beginner |
| Est. time | 6 min |
| Namespace | `lab-svc-beginner` |

## Scenario

A Deployment `web` (label `app=web`, container port `80`) already
runs in namespace `lab-svc-beginner` (see `setup.sh`).

Create a `ClusterIP` Service `web` that selects `app=web` and
exposes `port: 80` to `targetPort: 80`. It must have endpoints.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Service `web` is ClusterIP selecting app=web
2. Service `web` exposes port 80 -> targetPort 80
3. Service `web` has at least one endpoint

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
