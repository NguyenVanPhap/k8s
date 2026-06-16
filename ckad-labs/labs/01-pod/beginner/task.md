# Pod (Beginner): Run a single Pod

| Field | Value |
|-------|-------|
| Topic | Pod |
| Track | Concept |
| Level | Beginner |
| Est. time | 5 min |
| Namespace | `lab-pod-beginner` |

## Scenario

Run a single Pod named `web` using image `nginx:1.27` in namespace
`lab-pod-beginner`. The Pod should expose container port `80` and
carry the label `app=web`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `web` exists
2. Pod `web` uses image nginx:1.27
3. Pod `web` has label app=web
4. Pod `web` is Running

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
