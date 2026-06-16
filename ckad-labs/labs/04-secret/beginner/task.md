# Secret (Beginner): Env var from a Secret

| Field | Value |
|-------|-------|
| Topic | Secret |
| Track | Concept |
| Level | Beginner |
| Est. time | 6 min |
| Namespace | `lab-secret-beginner` |

## Scenario

In namespace `lab-secret-beginner`:

1. Create an Opaque Secret `db-cred` with key `DB_PASSWORD=s3cr3t`.
2. Create a Pod `app` (image `busybox:1.36`, command
   `["sh","-c","test -n \"$DB_PASSWORD\" && sleep 3600"]`) that
   injects `DB_PASSWORD` from the Secret via `secretKeyRef`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Secret `db-cred` has key DB_PASSWORD
2. Pod `app` injects DB_PASSWORD from the Secret
3. Pod `app` is Running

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
