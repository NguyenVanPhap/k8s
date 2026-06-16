# CronJobs (Intermediate): Concurrency and history limits

| Field | Value |
|-------|-------|
| Topic | CronJobs |
| Track | Concept |
| Level | Intermediate |
| Est. time | 8 min |
| Namespace | `lab-cron-intermediate` |

## Scenario

In namespace `lab-cron-intermediate`, create a CronJob `nightly`
(`schedule: "0 2 * * *"`, image `busybox:1.36`, container `job`,
command `["sh","-c","echo nightly"]`, `restartPolicy: OnFailure`)
with:

- `concurrencyPolicy: Forbid`
- `successfulJobsHistoryLimit: 3`
- `failedJobsHistoryLimit: 1`

## Setup

```bash
bash setup.sh
```

## Your tasks

1. CronJob `nightly` concurrencyPolicy is Forbid
2. History limits are 3 (success) and 1 (failed)
3. CronJob `nightly` exists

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
