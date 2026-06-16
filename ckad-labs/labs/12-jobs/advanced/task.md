# Jobs (Advanced): backoffLimit and activeDeadlineSeconds

| Field | Value |
|-------|-------|
| Topic | Jobs |
| Track | Concept |
| Level | Advanced |
| Est. time | 9 min |
| Namespace | `lab-jobs-advanced` |

## Scenario

In namespace `lab-jobs-advanced`, create a Job `bounded`
(image `busybox:1.36`, container `worker`, command
`["sh","-c","echo ok"]`, `restartPolicy: Never`) with
`backoffLimit: 2` and `activeDeadlineSeconds: 60`. It must Complete.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Job `bounded` backoffLimit is 2
2. Job `bounded` activeDeadlineSeconds is 60
3. Job `bounded` reaches Complete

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
