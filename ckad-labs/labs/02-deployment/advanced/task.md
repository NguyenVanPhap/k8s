# Deployment (Advanced): Rollout undo and update strategy

| Field | Value |
|-------|-------|
| Topic | Deployment |
| Track | Concept |
| Level | Advanced |
| Est. time | 10 min |
| Namespace | `lab-deploy-advanced` |

## Scenario

A Deployment `web` runs in namespace `lab-deploy-advanced`. A bad
update set the image to `nginx:does-not-exist` (see `setup.sh`),
so the new ReplicaSet cannot become ready.

1. Roll back to the previous working revision (image `nginx:1.27`).
2. Set the update strategy to `RollingUpdate` with
   `maxSurge: 1` and `maxUnavailable: 0`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` image restored to nginx:1.27
2. Strategy is RollingUpdate with maxSurge=1, maxUnavailable=0
3. Deployment `web` is fully available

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
