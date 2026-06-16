# TS-28: Init writes to a path the app can't see

| Field | Value |
|-------|-------|
| Topic | Init / volume |
| Track | Troubleshooting |
| Est. time | 12 min |
| Namespace | `ts-init-volume` |

## Scenario

The init container seeds `/work/index.html`, but it mounts the
shared volume at `/data` while the main container reads `/work`.
The main container crashes. Fix the init container's mountPath to
`/work`. You may recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Init container mounts content at /work
2. Pod `web` is Running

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
