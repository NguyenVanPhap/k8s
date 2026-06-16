# k8s

Workspace for CKAD-oriented Kubernetes practice on a local cluster (Docker
Desktop, kind, minikube, etc.). Everything here is hands-on: `kubectl`, YAML,
and cluster troubleshooting — no theory-only content.

## Projects

| Project | Purpose | Start here |
|---------|---------|------------|
| [ckad-labs/](ckad-labs/) | **Skill labs** — 85 short, graded drills (42 progressive + 43 troubleshooting). Build muscle memory before mock exams. | [labs/01-pod/beginner](ckad-labs/labs/01-pod/beginner/) |
| [ckad-simulator/](ckad-simulator/) | **Mock exams** — full-length, timed CKAD-style exams (~15 tasks, scored /100). Killer.sh-style. | [exams/full-001](ckad-simulator/exams/full-001/) |

### Suggested path

1. **ckad-labs** — work topics Beginner → Advanced, then that topic's troubleshooting labs.
2. **ckad-simulator** — timed mock exams when labs feel comfortable.

## Prerequisites

- Kubernetes cluster enabled (e.g. Docker Desktop → Settings → Kubernetes)
- `kubectl` on your PATH and pointing at the cluster
- Bash for lab/exam scripts (WSL or Git Bash on Windows)
- Python 3.9+ only for **generating** new ckad-simulator exams (not required to *run* labs)

Verify the cluster:

```powershell
kubectl cluster-info
kubectl get nodes
```

## Quick start (ckad-labs)

```bash
cd ckad-labs/labs/01-pod/beginner
bash setup.sh
# solve tasks in task.md
bash grader.sh
bash setup.sh --clean
```

## Quick start (ckad-simulator exam)

```bash
cd ckad-simulator/exams/full-001
bash setup.sh
# solve tasks in task.md (~120 min)
bash grader.sh
bash setup.sh --clean
```

## Kubernetes Dashboard token

If you use the Kubernetes Dashboard, save the admin service-account token
locally — **do not commit it**:

```bash
kubectl -n kubernetes-dashboard create token admin-user > dashboard-token
```

On Windows (PowerShell), from the repo root:

```powershell
kubectl -n kubernetes-dashboard create token admin-user | Out-File -Encoding utf8 dashboard-token
```

Paste the token into the Dashboard login screen. The files `dashboard-token`,
`dashboard-token.txt`, and `token.txt` are listed in [.gitignore](.gitignore).

## Layout

```
k8s/
├── README.md
├── .gitignore
├── ckad-labs/          # graded skill labs
└── ckad-simulator/     # timed mock exams + generator
```
