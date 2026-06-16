# Jobs (Intermediate): Parallelism and completions

| Field | Value |
|-------|-------|
| Topic | Jobs |
| Track | Concept |
| Level | Intermediate |
| Est. time | 8 min |
| Namespace | `lab-jobs-intermediate` |

## Scenario

In namespace `lab-jobs-intermediate`, create a Job `batch`
(image `busybox:1.36`, container `worker`, command
`["sh","-c","echo work; sleep 2"]`, `restartPolicy: Never`) with
`completions: 6` and `parallelism: 3`. It must run to Complete.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Job `batch` has completions=6 and parallelism=3
2. Job `batch` reaches Complete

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
