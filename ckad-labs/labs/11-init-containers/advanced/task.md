# Init Containers (Advanced): Two ordered inits

| Field | Value |
|-------|-------|
| Topic | Init Containers |
| Track | Concept |
| Level | Advanced |
| Est. time | 10 min |
| Namespace | `lab-init-advanced` |

## Scenario

In namespace `lab-init-advanced`, create a Pod `app`
(label `app=app`) with two init containers that run in order, then
a main container:

- init `step1` (`busybox:1.36`, `["sh","-c","echo one > /work/a"]`)
- init `step2` (`busybox:1.36`,
  `["sh","-c","test -f /work/a && echo two > /work/b"]`)
- main `app` (`busybox:1.36`,
  `["sh","-c","cat /work/a /work/b; sleep 3600"]`)

All share emptyDir `work` at `/work`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod has init containers step1 then step2 in order
2. All init containers completed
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
