# TS-15: Service points at the wrong targetPort

| Field | Value |
|-------|-------|
| Topic | Service / targetPort |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-svc-targetport` |

## Scenario

Service `web` has endpoints but traffic fails: the `targetPort` is
8080 while the container listens on 80. Fix `targetPort` to 80.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Service `web` targetPort is 80
2. Service `web` has at least one endpoint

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
