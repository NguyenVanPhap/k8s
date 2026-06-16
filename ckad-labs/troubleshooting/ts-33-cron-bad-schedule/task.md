# TS-33: CronJob has an invalid schedule

| Field | Value |
|-------|-------|
| Topic | CronJobs / schedule |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-cron-schedule` |

## Scenario

CronJob `report` never fires: its schedule `*/5 * * *` has only 4
fields. Fix it to the valid 5-field expression `*/5 * * * *`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. CronJob `report` schedule is */5 * * * *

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
