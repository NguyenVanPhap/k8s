# Multi-container (Beginner): Sidecar sharing emptyDir

| Field | Value |
|-------|-------|
| Topic | Multi-container Pods |
| Track | Concept |
| Level | Beginner |
| Est. time | 8 min |
| Namespace | `lab-multi-beginner` |

## Scenario

In namespace `lab-multi-beginner`, create a Pod `pair`
(label `app=pair`) with two containers sharing an `emptyDir`
volume `shared` mounted at `/data` in both:

- `writer` (`busybox:1.36`): `["sh","-c","echo hi > /data/msg; sleep 3600"]`
- `reader` (`busybox:1.36`): `["sh","-c","sleep 3600"]`

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `pair` has containers writer and reader
2. Both containers mount shared at /data
3. Pod `pair` is Ready (2/2)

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
