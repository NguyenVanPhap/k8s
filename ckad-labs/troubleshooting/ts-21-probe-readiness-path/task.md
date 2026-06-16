# TS-21: Readiness probe wrong path keeps Pod out of Service

| Field | Value |
|-------|-------|
| Topic | Probes / readiness |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-probe-readiness` |

## Scenario

Service `web` has no endpoints because the Deployment's readiness
probe targets `/healthz` (404), so Pods never become Ready. Point
readiness at `/` so the Pods are Ready and the Service gets
endpoints.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Readiness path is /
2. Service `web` has at least one endpoint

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
