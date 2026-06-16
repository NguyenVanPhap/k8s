# Ingress (Advanced): Exact path + default backend

| Field | Value |
|-------|-------|
| Topic | Ingress |
| Track | Concept |
| Level | Advanced |
| Est. time | 10 min |
| Namespace | `lab-ing-advanced` |

## Scenario

Requires an Ingress controller in the cluster (e.g. ingress-nginx).

A Service `web` (port 80) runs in namespace `lab-ing-advanced`.
Create an Ingress `web` with:

- an `ingressClassName: nginx`
- host `api.local`, path `/healthz` with `pathType: Exact` ->
  Service `web:80`

## Setup

```bash
bash setup.sh
```

## Your tasks

1. Ingress `web` ingressClassName is nginx
2. Path /healthz uses pathType Exact
3. Backend is web:80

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
