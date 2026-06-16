# TS-05: Deployment rollout stuck on a bad image

| Field | Value |
|-------|-------|
| Topic | Deployment / rollout |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-deploy-image` |

## Scenario

Deployment `api` is stuck mid-rollout: new Pods cannot pull the
image. Fix the image so the rollout completes with 3 ready
replicas. Do not change replicas or labels.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `api` uses a valid image
2. Deployment `api` is available (3/3)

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
