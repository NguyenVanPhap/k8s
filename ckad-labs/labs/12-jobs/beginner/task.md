# Jobs (Beginner): A single-completion Job

| Field | Value |
|-------|-------|
| Topic | Jobs |
| Track | Concept |
| Level | Beginner |
| Est. time | 6 min |
| Namespace | `lab-jobs-beginner` |

## Scenario

In namespace `lab-jobs-beginner`, create a Job `hello`
(image `busybox:1.36`, container `hello`, command
`["sh","-c","echo done"]`, `restartPolicy: Never`). It must run to
Complete.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Job `hello` restartPolicy is Never
2. Job `hello` reaches Complete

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
