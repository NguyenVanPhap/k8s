# TS-07: Deployment rollout is paused

| Field | Value |
|-------|-------|
| Topic | Deployment / rollout |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-deploy-paused` |

## Scenario

Deployment `web` was updated to image nginx:1.27 but the change is
not rolling out - the rollout is paused. Resume it so the new image
is live and the Deployment is available. Keep 2 replicas.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` is not paused
2. Deployment `web` is available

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
