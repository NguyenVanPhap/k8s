# Deployment (Intermediate): Rolling update of the image

| Field | Value |
|-------|-------|
| Topic | Deployment |
| Track | Concept |
| Level | Intermediate |
| Est. time | 8 min |
| Namespace | `lab-deploy-intermediate` |

## Scenario

A Deployment `web` (image `nginx:1.25`, 3 replicas) already runs in
namespace `lab-deploy-intermediate` (see `setup.sh`).

Perform a rolling update so the container image becomes `nginx:1.27`,
and confirm the rollout completes. Do not change the replica count.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` now uses image nginx:1.27
2. Deployment `web` still has 3 replicas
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
