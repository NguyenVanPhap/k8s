# TS-14: Service has no endpoints (selector mismatch)

| Field | Value |
|-------|-------|
| Topic | Service / selector |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-svc-selector` |

## Scenario

Service `web` returns no endpoints. The Deployment `web` Pods are
healthy, but the Service selector does not match their labels. Fix
the Service selector so it has endpoints. Pods are labelled
`app=web`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Service `web` selector is app=web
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
