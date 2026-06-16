# Readiness Probe (Beginner): HTTP GET readiness

| Field | Value |
|-------|-------|
| Topic | Readiness Probe |
| Track | Concept |
| Level | Beginner |
| Est. time | 7 min |
| Namespace | `lab-readiness-beginner` |

## Scenario

In namespace `lab-readiness-beginner`, create a Pod `web`
(image `nginx:1.27`, port 80, label `app=web`) with an HTTP readiness
probe: GET `/` on port `80`, `initialDelaySeconds: 3`,
`periodSeconds: 5`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `web` has a readiness probe
2. Readiness probe is HTTP GET / on port 80
3. Pod `web` is Ready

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
