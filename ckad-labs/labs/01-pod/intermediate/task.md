# Pod (Intermediate): Env vars, labels and resources

| Field | Value |
|-------|-------|
| Topic | Pod |
| Track | Concept |
| Level | Intermediate |
| Est. time | 8 min |
| Namespace | `lab-pod-intermediate` |

## Scenario

Create a Pod named `api` (image `busybox:1.36`) in namespace
`lab-pod-intermediate` that:

- runs the command `["sh","-c","echo $TIER-$REGION; sleep 3600"]`
- sets env vars `TIER=backend` and `REGION=eu`
- has labels `app=api` and `tier=backend`
- declares resource requests `cpu=50m`, `memory=32Mi`

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `api` has env TIER=backend
2. Pod `api` has env REGION=eu
3. Pod `api` has labels app=api and tier=backend
4. Pod `api` requests cpu=50m and memory=32Mi
5. Pod `api` is Running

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
