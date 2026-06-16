# Readiness Probe (Advanced): gate Service endpoints

| Field | Value |
|-------|-------|
| Topic | Readiness Probe |
| Track | Concept |
| Level | Advanced |
| Est. time | 10 min |
| Namespace | `lab-readiness-advanced` |

## Scenario

In namespace `lab-readiness-advanced`:

1. Create a Deployment `web` (image `nginx:1.27`, 2 replicas,
   label `app=web`, port 80) with an HTTP readiness probe on `/`
   port 80.
2. Create a ClusterIP Service `web` selecting `app=web` on port 80.

Because readiness passes, the Service must show endpoints.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` has a readiness probe
2. Deployment `web` is available
3. Service `web` selects app=web and has endpoints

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
