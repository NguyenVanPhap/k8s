# TS-31: Job rejected (invalid restartPolicy)

| Field | Value |
|-------|-------|
| Topic | Jobs / restartPolicy |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-job-restart` |

## Scenario

Job `once` failed to apply because its pod template uses
`restartPolicy: Always`, which Jobs forbid. Set it to `Never` (or
`OnFailure`) so the Job runs to Complete.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Job pod template restartPolicy is Never or OnFailure
2. Job `once` reaches Complete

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
