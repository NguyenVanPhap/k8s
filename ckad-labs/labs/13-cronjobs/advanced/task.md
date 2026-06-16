# CronJobs (Advanced): Suspend and startingDeadlineSeconds

| Field | Value |
|-------|-------|
| Topic | CronJobs |
| Track | Concept |
| Level | Advanced |
| Est. time | 8 min |
| Namespace | `lab-cron-advanced` |

## Scenario

In namespace `lab-cron-advanced`, create a CronJob `maint`
(`schedule: "*/10 * * * *"`, image `busybox:1.36`, container `job`,
command `["sh","-c","echo maint"]`, `restartPolicy: OnFailure`)
that is initially **suspended** (`suspend: true`) and sets
`startingDeadlineSeconds: 120`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. CronJob `maint` is suspended
2. startingDeadlineSeconds is 120
3. CronJob `maint` exists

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
