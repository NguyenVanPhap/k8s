# ConfigMap (Beginner): Single env var from a ConfigMap

| Field | Value |
|-------|-------|
| Topic | ConfigMap |
| Track | Concept |
| Level | Beginner |
| Est. time | 6 min |
| Namespace | `lab-cm-beginner` |

## Scenario

In namespace `lab-cm-beginner`:

1. Create a ConfigMap `app-config` with key `LOG_LEVEL=debug`.
2. Create a Pod `app` (image `busybox:1.36`, command
   `["sh","-c","echo $LOG_LEVEL; sleep 3600"]`) that injects
   `LOG_LEVEL` as an env var via `configMapKeyRef`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. ConfigMap `app-config` has LOG_LEVEL=debug
2. Pod `app` injects LOG_LEVEL from the ConfigMap
3. Pod `app` is Running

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
