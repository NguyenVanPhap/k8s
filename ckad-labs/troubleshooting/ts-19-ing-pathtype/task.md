# TS-19: Ingress has an invalid path/pathType

| Field | Value |
|-------|-------|
| Topic | Ingress / path |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-ing-path` |

## Scenario

Requires an Ingress controller; the grading checks the Ingress spec.

Ingress `web` was created with a path that does not start with `/`
and is missing `pathType`. Set path `/` and `pathType: Prefix`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Ingress path is / with pathType Prefix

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
