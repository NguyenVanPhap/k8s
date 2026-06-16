# Secret (Intermediate): Load all keys with envFrom

| Field | Value |
|-------|-------|
| Topic | Secret |
| Track | Concept |
| Level | Intermediate |
| Est. time | 7 min |
| Namespace | `lab-secret-intermediate` |

## Scenario

In namespace `lab-secret-intermediate`:

1. Create an Opaque Secret `api-cred` with `API_USER=svc` and
   `API_KEY=abcd1234`.
2. Create a Pod `app` (image `busybox:1.36`, command
   `["sh","-c","echo $API_USER; sleep 3600"]`) that loads all keys
   using `envFrom.secretRef`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Secret `api-cred` has API_USER and API_KEY
2. Pod `app` uses envFrom secretRef api-cred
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
