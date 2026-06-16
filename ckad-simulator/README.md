# CKAD Simulator

A local, Killer.sh-style CKAD practice platform. A Python generator assembles
full-length, realistic CKAD exams (~15-17 tasks, ~120 minutes) from a templated
task library covering the core CKAD objects. Each generated exam ships with a
broken-cluster setup script, a `kubectl`-based grader scored out of 100, and a
reference solution.

## Features

- Generates realistic CKAD exams (no theory questions, exam-style phrasing).
- Auto-generates Kubernetes manifests (broken and reference).
- `setup.sh` deploys broken / incomplete resources to your cluster.
- `grader.sh` verifies your solution with `kubectl`, printing PASS/FAIL per
  requirement and a final score out of 100.
- Reference `solution.yaml` for every exam.
- 70% troubleshooting / 30% creation task mix.
- Topic coverage: Deployment, ConfigMap, Secret, Service, Ingress, Probes,
  Jobs, CronJobs, Multi-container Pods, PVC.

## Requirements

- Python 3.9+
- `kubectl` configured against a cluster (Docker Desktop, kind, minikube, ...)
- Bash (Linux, macOS, WSL, or Git Bash on Windows) to run `setup.sh` / `grader.sh`
- An Ingress controller is recommended for ingress tasks (e.g. ingress-nginx)

## Install

```bash
cd ckad-simulator
python -m pip install -r requirements.txt
```

## Usage

Generate three full exams (deterministic via seed):

```bash
python cli/ckad.py generate --size full --count 3 --seed 1
```

List generated exams:

```bash
python cli/ckad.py list
```

Remove generated exams:

```bash
python cli/ckad.py clean --all
```

### Sitting an exam

```bash
cd exams/<exam-id>
bash setup.sh            # deploy broken / scaffold resources
#   ... solve the tasks in task.md ...
bash grader.sh           # score your work out of 100
bash setup.sh --clean    # tear down all exam namespaces
```

## Layout

```
ckad-simulator/
├── exams/        # generated exams (one folder per exam)
├── templates/    # Jinja2 file templates + shared grader_lib.sh
├── generator/    # Python generator package
└── cli/          # command-line entrypoint
```

## How it works

```
cli/ckad.py generate
        │
        ▼
generator/builder.py ── selects tasks (70/30), balances topics,
        │                fits the time budget, allocates points to 100
        ▼
generator/tasks/* ── per-topic task templates (broken + reference YAML, checks)
        │
        ▼
generator/renderer.py + templates/*.j2
        │
        ▼
exams/<exam-id>/{task.md, setup.sh, grader.sh, solution.yaml, metadata.yaml}
```

Each exam folder is fully self-contained: `grader_lib.sh` is copied in so the
scripts run without the generator present.
