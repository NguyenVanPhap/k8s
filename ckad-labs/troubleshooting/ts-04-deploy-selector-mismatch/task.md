# TS-04: Deployment selector/template label mismatch

| Field | Value |
|-------|-------|
| Topic | Deployment / selector |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-deploy-selector` |

## Scenario

Deployment `web` does not become ready. The Pod template labels do
not match `spec.selector.matchLabels`. Align them so the Deployment
reaches 2 ready replicas. Keep the selector `app=web`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod template label app=web matches the selector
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
