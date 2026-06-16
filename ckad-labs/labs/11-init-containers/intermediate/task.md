# Init Containers (Intermediate): Init writes a shared file

| Field | Value |
|-------|-------|
| Topic | Init Containers |
| Track | Concept |
| Level | Intermediate |
| Est. time | 9 min |
| Namespace | `lab-init-intermediate` |

## Scenario

In namespace `lab-init-intermediate`, create a Pod `web`
(label `app=web`) where an init container seeds content that the
main container serves:

- emptyDir volume `content` mounted at `/work` in both
- init `seed` (`busybox:1.36`,
  `["sh","-c","echo seeded > /work/index.html"]`)
- main `web` (`busybox:1.36`,
  `["sh","-c","cat /work/index.html; sleep 3600"]`)

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Init container `seed` mounts content at /work
2. Main container `web` mounts content at /work
3. Init completed and Pod is Ready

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
