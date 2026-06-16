# TS-34: CronJob is suspended

| Field | Value |
|-------|-------|
| Topic | CronJobs / suspend |
| Track | Troubleshooting |
| Est. time | 9 min |
| Namespace | `ts-cron-suspend` |

## Scenario

CronJob `nightly` never schedules because it is suspended. Set
`suspend: false` so it can run on its schedule.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. CronJob `nightly` is not suspended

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
