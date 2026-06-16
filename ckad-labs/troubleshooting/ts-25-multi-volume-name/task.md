# TS-25: volumeMount references an undefined volume

| Field | Value |
|-------|-------|
| Topic | Multi-container / volume name |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-multi-name` |

## Scenario

Pod `app` will not create: a container mounts volume `data` but the
Pod defines a volume named `data-vol`. Make the names match so the
Pod runs. You may recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. volumeMount and volume names match (data)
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
