# TS-29: Init container image cannot be pulled

| Field | Value |
|-------|-------|
| Topic | Init / image |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-init-image` |

## Scenario

Pod `app` is stuck at `Init:ImagePullBackOff` - the init container
uses a non-existent image tag. Fix it to `busybox:1.36`. You may
recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Init container uses a valid image
2. Init completed and Pod Ready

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
