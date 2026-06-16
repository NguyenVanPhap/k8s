# Secret (Advanced): Mount a Secret as a read-only volume

| Field | Value |
|-------|-------|
| Topic | Secret |
| Track | Concept |
| Level | Advanced |
| Est. time | 9 min |
| Namespace | `lab-secret-advanced` |

## Scenario

In namespace `lab-secret-advanced`:

1. Create an Opaque Secret `tls-meta` with key `token=xyz789`.
2. Create a Pod `app` (image `busybox:1.36`, command
   `["sh","-c","cat /etc/secret/token; sleep 3600"]`) that mounts
   the Secret as a **read-only** volume at `/etc/secret`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Secret `tls-meta` has key token
2. Pod `app` volume is backed by Secret tls-meta
3. Secret volume mounted read-only at /etc/secret
4. Pod `app` is Running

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
