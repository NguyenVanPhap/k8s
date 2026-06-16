# TS-08: Pod fails - missing ConfigMap key

| Field | Value |
|-------|-------|
| Topic | ConfigMap / key |
| Track | Troubleshooting |
| Est. time | 11 min |
| Namespace | `ts-cm-missing-key` |

## Scenario

Pod `app` is in `CreateContainerConfigError`: it references key
`APP_MODE` from ConfigMap `app-config`, which lacks that key. Add
`APP_MODE=production` to the ConfigMap (keep existing keys) and get
the Pod Running. You may recreate the Pod.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. ConfigMap has APP_MODE=production
2. ConfigMap keeps LOG_LEVEL=info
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
