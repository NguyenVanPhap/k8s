# Service (Advanced): Multi-port with named targetPort

| Field | Value |
|-------|-------|
| Topic | Service |
| Track | Concept |
| Level | Advanced |
| Est. time | 9 min |
| Namespace | `lab-svc-advanced` |

## Scenario

In namespace `lab-svc-advanced`, a Deployment `web` exposes two
named container ports: `http` (80) and `metrics` (9090)
(see `setup.sh`).

Create a ClusterIP Service `web` with two ports:

- `name: http`, `port: 80`, `targetPort: http`
- `name: metrics`, `port: 9090`, `targetPort: metrics`

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Service `web` http port 80 -> targetPort http
2. Service `web` metrics port 9090 -> targetPort metrics
3. Service `web` has at least one endpoint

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
