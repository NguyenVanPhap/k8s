# TS-35: CronJob jobTemplate has invalid restartPolicy

| Field | Value |
|-------|-------|
| Topic | CronJobs / template |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-cron-restart` |

## Scenario

CronJob `cleanup` was rejected: its jobTemplate pod uses
`restartPolicy: Always`, which batch workloads forbid. Set it to
`OnFailure`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. jobTemplate restartPolicy is OnFailure or Never
2. CronJob `cleanup` exists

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
