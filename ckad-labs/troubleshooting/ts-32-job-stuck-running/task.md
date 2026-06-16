# TS-32: Job never finishes (long-running command)

| Field | Value |
|-------|-------|
| Topic | Jobs / completion |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-job-running` |

## Scenario

Job `batch` (completions 2) never reaches Complete: its command
sleeps forever instead of exiting. Make the command finish so all
completions succeed. Delete and recreate the Job.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Job `batch` reaches Complete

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
