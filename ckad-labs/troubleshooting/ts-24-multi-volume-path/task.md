# TS-24: Sidecar reads the wrong shared path

| Field | Value |
|-------|-------|
| Topic | Multi-container / volume |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-multi-path` |

## Scenario

Pod `pair` has a `writer` that writes `/data/msg` and a `reader`
that should read it, but the reader mounts the shared volume at
`/wrong`. Mount it at `/data` in the reader so both share the
directory and the Pod is Ready (2/2). You may recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. reader mounts shared at /data
2. Pod `pair` is Ready (2/2)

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
