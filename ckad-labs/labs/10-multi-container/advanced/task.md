# Multi-container (Advanced): Ambassador + resource splits

| Field | Value |
|-------|-------|
| Topic | Multi-container Pods |
| Track | Concept |
| Level | Advanced |
| Est. time | 10 min |
| Namespace | `lab-multi-advanced` |

## Scenario

In namespace `lab-multi-advanced`, create a Pod `proxyapp`
(label `app=proxyapp`) with two containers:

- `app` (`busybox:1.36`, `["sh","-c","sleep 3600"]`) with requests
  `cpu=50m, memory=32Mi`
- `proxy` (`nginx:1.27`, port 80) with requests `cpu=25m, memory=16Mi`

Both containers must be Ready (2/2).

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Container `app` requests cpu=50m, memory=32Mi
2. Container `proxy` requests cpu=25m, memory=16Mi
3. Pod `proxyapp` is Ready (2/2)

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
