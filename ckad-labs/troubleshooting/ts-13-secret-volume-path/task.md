# TS-13: Secret volume mounted at the wrong path

| Field | Value |
|-------|-------|
| Topic | Secret / volume |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-secret-path` |

## Scenario

Pod `app` reads `/etc/secret/token` but the Secret volume is
mounted at `/etc/wrong`, so the container crashes. Fix the
mountPath to `/etc/secret`. You may recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Secret volume mounts at /etc/secret
2. Pod `app` is Running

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
