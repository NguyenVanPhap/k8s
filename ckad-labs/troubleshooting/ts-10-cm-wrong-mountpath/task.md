# TS-10: ConfigMap volume mounted at the wrong path

| Field | Value |
|-------|-------|
| Topic | ConfigMap / volume |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-cm-mountpath` |

## Scenario

Pod `web` should serve a file from ConfigMap `web-content` at
`/usr/share/nginx/html/index.html`, but the volume is mounted at
`/wrong`. The container command checks the right path and crashes.
Fix the mountPath (and subPath) so the Pod runs. You may recreate
the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Volume mounts at /usr/share/nginx/html/index.html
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
