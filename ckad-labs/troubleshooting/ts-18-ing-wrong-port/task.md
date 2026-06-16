# TS-18: Ingress backend uses the wrong Service port

| Field | Value |
|-------|-------|
| Topic | Ingress / port |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-ing-port` |

## Scenario

Requires an Ingress controller; the grading checks the Ingress spec.

Ingress `web` targets Service `web` on port `8080`, but the Service
listens on `80`. Fix the backend port number to `80`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Ingress backend port is 80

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
