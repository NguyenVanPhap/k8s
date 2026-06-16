# Ingress (Beginner): Single host rule

| Field | Value |
|-------|-------|
| Topic | Ingress |
| Track | Concept |
| Level | Beginner |
| Est. time | 7 min |
| Namespace | `lab-ing-beginner` |

## Scenario

Requires an Ingress controller in the cluster (e.g. ingress-nginx).

A Service `web` (port 80) runs in namespace `lab-ing-beginner`.
Create an Ingress `web` that routes host `web.local`, path `/`
(`pathType: Prefix`) to Service `web` on port `80`.

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Ingress `web` host is web.local
2. Ingress `web` path / Prefix -> web:80
3. Ingress backend port is 80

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
