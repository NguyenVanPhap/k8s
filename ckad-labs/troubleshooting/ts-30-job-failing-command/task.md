# TS-30: Job never completes (command fails)

| Field | Value |
|-------|-------|
| Topic | Jobs / command |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-job-fail` |

## Scenario

Job `migrate` exhausts its retries and never completes - the
command exits non-zero. Fix the command to succeed (exit 0). Jobs
are largely immutable, so delete and recreate `migrate`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Job `migrate` reaches Complete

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
