# Startup Probe (Beginner): HTTP startup probe

| Field | Value |
|-------|-------|
| Topic | Startup Probe |
| Track | Concept |
| Level | Beginner |
| Est. time | 7 min |
| Namespace | `lab-startup-beginner` |

## Scenario

In namespace `lab-startup-beginner`, create a Pod `web`
(image `nginx:1.27`, port 80, label `app=web`) with an HTTP startup
probe: GET `/` on port `80`, `failureThreshold: 30`,
`periodSeconds: 5` (allowing up to ~150s to start).

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `web` has a startup probe
2. Startup probe is HTTP GET / on port 80 with failureThreshold 30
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
