# Ingress (Intermediate): Path-based fanout

| Field | Value |
|-------|-------|
| Topic | Ingress |
| Track | Concept |
| Level | Intermediate |
| Est. time | 9 min |
| Namespace | `lab-ing-intermediate` |

## Scenario

Requires an Ingress controller in the cluster (e.g. ingress-nginx).

Two Services `app1` and `app2` (both port 80) run in namespace
`lab-ing-intermediate`. Create an Ingress `fanout` on host
`shop.local` that routes:

- `/app1` (Prefix) -> Service `app1:80`
- `/app2` (Prefix) -> Service `app2:80`

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Ingress `fanout` /app1 -> app1:80
2. Ingress `fanout` /app2 -> app2:80
3. Ingress host is shop.local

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
