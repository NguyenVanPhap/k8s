# TS-11: Pod references a non-existent Secret key

| Field | Value |
|-------|-------|
| Topic | Secret / key |
| Track | Troubleshooting |
| Est. time | 10 min |
| Namespace | `ts-secret-key` |

## Scenario

Pod `app` injects `DB_PASSWORD` from Secret `db-cred` using key
`DATABASE_PASSWORD`, but the Secret's key is `DB_PASSWORD`. Fix the
reference (do not change the Secret) so the Pod runs. You may
recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. secretKeyRef key is DB_PASSWORD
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
