# Multi-container (Intermediate): Log sidecar

| Field | Value |
|-------|-------|
| Topic | Multi-container Pods |
| Track | Concept |
| Level | Intermediate |
| Est. time | 9 min |
| Namespace | `lab-multi-intermediate` |

## Scenario

In namespace `lab-multi-intermediate`, create a Pod `web`
(label `app=web`) with:

- main container `app` (`nginx:1.27`, port 80) mounting emptyDir
  `logs` at `/var/log/app`
- sidecar `shipper` (`busybox:1.36`,
  `["sh","-c","tail -F /var/log/app/access.log 2>/dev/null || sleep 3600"]`)
  mounting the same `logs` volume at `/var/log/app`

Both containers must be Ready (2/2).

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `web` has containers app and shipper
2. Both containers mount logs at /var/log/app
3. Pod `web` is Ready (2/2)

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
