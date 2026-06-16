# TS-12: Pod references a Secret that does not exist

| Field | Value |
|-------|-------|
| Topic | Secret / missing |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-secret-missing` |

## Scenario

Pod `app` cannot start because it references Secret `api-cred`,
which was never created. Create the Opaque Secret `api-cred` with
key `API_KEY=topsecret`, then get the Pod Running. You may recreate
the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Secret `api-cred` exists with key API_KEY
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
