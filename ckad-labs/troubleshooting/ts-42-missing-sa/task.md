# TS-42: Deployment references a missing ServiceAccount

| Field | Value |
|-------|-------|
| Topic | General / ServiceAccount |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-missing-sa` |

## Scenario

Deployment `web` creates no Pods: its template references
ServiceAccount `deploy-bot`, which does not exist. Create the
ServiceAccount `deploy-bot` so the Deployment becomes available.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. ServiceAccount `deploy-bot` exists
2. Deployment `web` is available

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
