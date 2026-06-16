# Pod (Advanced): command/args and securityContext

| Field | Value |
|-------|-------|
| Topic | Pod |
| Track | Concept |
| Level | Advanced |
| Est. time | 9 min |
| Namespace | `lab-pod-advanced` |

## Scenario

Create a Pod named `secure` (image `busybox:1.36`) in namespace
`lab-pod-advanced` that:

- uses `command: ["sh","-c"]` and `args: ["id; sleep 3600"]`
- runs as non-root with `runAsUser: 1000` (pod-level securityContext)
- sets container `securityContext.allowPrivilegeEscalation: false`
- has `restartPolicy: OnFailure`

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Pod `secure` runAsUser is 1000
2. Container disables privilege escalation
3. Pod uses command sh -c and args
4. Pod restartPolicy is OnFailure
5. Pod `secure` is Running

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
