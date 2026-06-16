# Init Containers (Beginner): One init that waits

| Field | Value |
|-------|-------|
| Topic | Init Containers |
| Track | Concept |
| Level | Beginner |
| Est. time | 7 min |
| Namespace | `lab-init-beginner` |

## Scenario

In namespace `lab-init-beginner`, create a Pod `app`
(label `app=app`) with:

- an init container `wait` (`busybox:1.36`,
  `["sh","-c","sleep 5"]`)
- a main container `app` (`nginx:1.27`, port 80)

The Pod becomes Ready only after the init container completes.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `app` has an init container named wait
2. Init container completed (exit 0)
3. Pod `app` is Ready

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
