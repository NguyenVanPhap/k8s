# Liveness Probe (Beginner): HTTP liveness

| Field | Value |
|-------|-------|
| Topic | Liveness Probe |
| Track | Concept |
| Level | Beginner |
| Est. time | 7 min |
| Namespace | `lab-liveness-beginner` |

## Scenario

In namespace `lab-liveness-beginner`, create a Pod `web`
(image `nginx:1.27`, port 80, label `app=web`) with an HTTP liveness
probe: GET `/` on port `80`, `initialDelaySeconds: 5`,
`periodSeconds: 10`. The Pod must run with 0 restarts.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `web` has a liveness probe
2. Liveness probe is HTTP GET / on port 80
3. Pod `web` is Running with 0 restarts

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
