# TS-17: Ingress points at a non-existent backend Service

| Field | Value |
|-------|-------|
| Topic | Ingress / backend |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-ing-backend` |

## Scenario

Requires an Ingress controller; the grading checks the Ingress spec.

Ingress `web` routes host `web.local` to Service `web-missing`,
which does not exist. The real Service is `web` on port 80. Fix the
backend service name.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Ingress backend service name is web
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
