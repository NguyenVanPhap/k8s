# TS-09: Pod references the wrong ConfigMap name

| Field | Value |
|-------|-------|
| Topic | ConfigMap / reference |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-cm-wrong-name` |

## Scenario

Pod `app` references ConfigMap `app-cfg`, but the real ConfigMap is
named `app-config`. Fix the Pod's reference (do not rename the
ConfigMap) so the Pod runs. You may recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod references ConfigMap app-config
2. Pod `app` is Running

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
