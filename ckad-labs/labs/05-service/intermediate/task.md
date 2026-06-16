# Service (Intermediate): NodePort service

| Field | Value |
|-------|-------|
| Topic | Service |
| Track | Concept |
| Level | Intermediate |
| Est. time | 7 min |
| Namespace | `lab-svc-intermediate` |

## Scenario

A Deployment `web` (label `app=web`, port `80`) runs in namespace
`lab-svc-intermediate`.

Create a `NodePort` Service `web-np` selecting `app=web`, with
`port: 80`, `targetPort: 80`, and `nodePort: 30080`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Service `web-np` is type NodePort
2. Service `web-np` nodePort is 30080
3. Service `web-np` has at least one endpoint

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
