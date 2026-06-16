# CronJobs (Beginner): A scheduled job

| Field | Value |
|-------|-------|
| Topic | CronJobs |
| Track | Concept |
| Level | Beginner |
| Est. time | 6 min |
| Namespace | `lab-cron-beginner` |

## Scenario

In namespace `lab-cron-beginner`, create a CronJob `report`
that runs every 5 minutes (`*/5 * * * *`), image `busybox:1.36`,
container `report`, command `["sh","-c","echo report"]`, job pods
using `restartPolicy: OnFailure`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. CronJob `report` schedule is */5 * * * *
2. Job template restartPolicy is OnFailure
3. CronJob `report` exists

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
