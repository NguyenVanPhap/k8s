# ConfigMap (Intermediate): Load all keys with envFrom

| Field | Value |
|-------|-------|
| Topic | ConfigMap |
| Track | Concept |
| Level | Intermediate |
| Est. time | 7 min |
| Namespace | `lab-cm-intermediate` |

## Scenario

In namespace `lab-cm-intermediate`:

1. Create a ConfigMap `settings` with `GREETING=hello` and
   `TIER=backend`.
2. Create a Pod `app` (image `busybox:1.36`, command
   `["sh","-c","echo $GREETING $TIER; sleep 3600"]`) that loads
   **all** keys from `settings` using `envFrom`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. ConfigMap `settings` has GREETING=hello and TIER=backend
2. Pod `app` uses envFrom configMapRef settings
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
