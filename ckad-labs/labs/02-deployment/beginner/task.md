# Deployment (Beginner): Create and scale

| Field | Value |
|-------|-------|
| Topic | Deployment |
| Track | Concept |
| Level | Beginner |
| Est. time | 6 min |
| Namespace | `lab-deploy-beginner` |

## Scenario

In namespace `lab-deploy-beginner`, create a Deployment named `web`
using image `nginx:1.27` with `2` replicas and label `app=web` on the
Pods. Then scale it to `4` replicas.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` exists
2. Deployment `web` uses image nginx:1.27
3. Deployment `web` is scaled to 4 replicas
4. Deployment `web` is fully available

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
