# ConfigMap (Advanced): Mount as a volume with subPath

| Field | Value |
|-------|-------|
| Topic | ConfigMap |
| Track | Concept |
| Level | Advanced |
| Est. time | 9 min |
| Namespace | `lab-cm-advanced` |

## Scenario

In namespace `lab-cm-advanced`:

1. Create a ConfigMap `web-content` with key `index.html` whose
   value is `Hello CKAD`.
2. Create a Pod `web` (image `busybox:1.36`, command
   `["sh","-c","cat /usr/share/web/index.html; sleep 3600"]`) that
   mounts the ConfigMap so the file appears at
   `/usr/share/web/index.html` (use a volume; `subPath` is fine).

## Setup

```bash
bash setup.sh
```

## Your tasks

1. ConfigMap `web-content` has key index.html
2. Pod `web` mounts a volume backed by ConfigMap web-content
3. Volume mounts under /usr/share/web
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
