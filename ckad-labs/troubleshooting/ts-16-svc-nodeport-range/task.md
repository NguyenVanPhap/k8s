# TS-16: NodePort out of valid range

| Field | Value |
|-------|-------|
| Topic | Service / NodePort |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-svc-nodeport` |

## Scenario

Service `web-np` failed to apply / is invalid because its
`nodePort: 80` is outside the allowed range (30000-32767). Set a
valid nodePort `30080` so the NodePort Service works with endpoints.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Service `web-np` is NodePort with nodePort 30080
2. Service `web-np` has at least one endpoint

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
