# TS-26: Duplicate container names

| Field | Value |
|-------|-------|
| Topic | Multi-container / names |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-multi-dup` |

## Scenario

Pod `app` is rejected because both containers are named `app`.
Rename the second container to `sidecar` so the Pod is created and
Ready (2/2). You may recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod has containers named app and sidecar
2. Pod `app` is Ready (2/2)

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
