# Startup Probe (Advanced): all three probes together

| Field | Value |
|-------|-------|
| Topic | Startup Probe |
| Track | Concept |
| Level | Advanced |
| Est. time | 10 min |
| Namespace | `lab-startup-advanced` |

## Scenario

In namespace `lab-startup-advanced`, create a Deployment `web`
(image `nginx:1.27`, 1 replica, label `app=web`, port 80) with all
three probes on port 80:

- startupProbe: httpGet `/`, `failureThreshold: 30`, `periodSeconds: 2`
- readinessProbe: httpGet `/`, `periodSeconds: 5`
- livenessProbe: tcpSocket port 80, `periodSeconds: 10`

The Deployment must be available with 0 restarts.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Deployment `web` has startup, readiness and liveness probes
2. Deployment `web` is available
3. `web` Pods have 0 restarts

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
