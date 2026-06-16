# CKAD Skill Labs

Progressive, hands-on Kubernetes labs to build kubectl and YAML-editing muscle
memory **before** attempting mock exams. Every lab is operational (no theory),
self-contained, and auto-graded PASS/FAIL.

> Labs only - this catalog deliberately contains no mock exams. For timed,
> full-length practice see the sibling `ckad-simulator/` project.

## Requirements

- `kubectl` configured against a cluster (Docker Desktop / kind / minikube)
- Bash (Linux, macOS, WSL, or Git Bash on Windows)
- PVC labs need a default StorageClass; Ingress labs need an ingress controller
  (e.g. ingress-nginx). Each affected `task.md` says so.

## How to use a lab

```bash
cd ckad-labs/labs/01-pod/beginner
bash setup.sh        # prepare the namespace (troubleshooting labs deploy broken resources)
#   ... solve the tasks in task.md using kubectl / YAML ...
bash grader.sh       # [PASS]/[FAIL] per requirement + final LAB RESULT
bash setup.sh --clean
```

Each lab folder is self-contained: `task.md`, `setup.sh`, `grader.sh`,
`solution.yaml`, `hints.md`, and a copied `grader_lib.sh`.

## Tracks

- `labs/` - progressive concept track. 14 topics, each with Beginner ->
  Intermediate -> Advanced labs (one concept per lab, ~5-10 min each).
- `troubleshooting/` - 40+ "break/fix" labs that mirror real CKAD operational
  failures (~10-15 min each).

## Topics

Pod, Deployment, ConfigMap, Secret, Service, Ingress, Readiness Probe,
Liveness Probe, Startup Probe, Multi-container Pods, Init Containers, Jobs,
CronJobs, PVC, plus a dedicated Troubleshooting track.

## Recommended progression

Work a topic top-to-bottom (Beginner -> Advanced), then do that topic's
troubleshooting labs. Suggested topic order:

1. Pod 2. Deployment 3. ConfigMap 4. Secret 5. Service 6. Ingress
7. Readiness Probe 8. Liveness Probe 9. Startup Probe 10. Multi-container
11. Init Containers 12. Jobs 13. CronJobs 14. PVC

A full lab index is at the bottom of this file.

## Rebuilding the catalog

The labs are static and committed. They were stamped from curated definitions
in `tools/labdefs/`. To regenerate after editing a definition:

```bash
python tools/build_labs.py            # rewrite all labs
python tools/build_labs.py --clean    # remove generated lab folders
```

## Lab index

Total: 85 labs (42 progressive, 43 troubleshooting).

### Progressive concept labs

| Path | Topic | Level | Est. | Namespace |
|------|-------|-------|------|-----------|
| [labs/01-pod/beginner/](labs/01-pod/beginner/) | Pod | Beginner | 5m | `lab-pod-beginner` |
| [labs/01-pod/intermediate/](labs/01-pod/intermediate/) | Pod | Intermediate | 8m | `lab-pod-intermediate` |
| [labs/01-pod/advanced/](labs/01-pod/advanced/) | Pod | Advanced | 9m | `lab-pod-advanced` |
| [labs/02-deployment/beginner/](labs/02-deployment/beginner/) | Deployment | Beginner | 6m | `lab-deploy-beginner` |
| [labs/02-deployment/intermediate/](labs/02-deployment/intermediate/) | Deployment | Intermediate | 8m | `lab-deploy-intermediate` |
| [labs/02-deployment/advanced/](labs/02-deployment/advanced/) | Deployment | Advanced | 10m | `lab-deploy-advanced` |
| [labs/03-configmap/beginner/](labs/03-configmap/beginner/) | ConfigMap | Beginner | 6m | `lab-cm-beginner` |
| [labs/03-configmap/intermediate/](labs/03-configmap/intermediate/) | ConfigMap | Intermediate | 7m | `lab-cm-intermediate` |
| [labs/03-configmap/advanced/](labs/03-configmap/advanced/) | ConfigMap | Advanced | 9m | `lab-cm-advanced` |
| [labs/04-secret/beginner/](labs/04-secret/beginner/) | Secret | Beginner | 6m | `lab-secret-beginner` |
| [labs/04-secret/intermediate/](labs/04-secret/intermediate/) | Secret | Intermediate | 7m | `lab-secret-intermediate` |
| [labs/04-secret/advanced/](labs/04-secret/advanced/) | Secret | Advanced | 9m | `lab-secret-advanced` |
| [labs/05-service/beginner/](labs/05-service/beginner/) | Service | Beginner | 6m | `lab-svc-beginner` |
| [labs/05-service/intermediate/](labs/05-service/intermediate/) | Service | Intermediate | 7m | `lab-svc-intermediate` |
| [labs/05-service/advanced/](labs/05-service/advanced/) | Service | Advanced | 9m | `lab-svc-advanced` |
| [labs/06-ingress/beginner/](labs/06-ingress/beginner/) | Ingress | Beginner | 7m | `lab-ing-beginner` |
| [labs/06-ingress/intermediate/](labs/06-ingress/intermediate/) | Ingress | Intermediate | 9m | `lab-ing-intermediate` |
| [labs/06-ingress/advanced/](labs/06-ingress/advanced/) | Ingress | Advanced | 10m | `lab-ing-advanced` |
| [labs/07-readiness-probe/beginner/](labs/07-readiness-probe/beginner/) | Readiness Probe | Beginner | 7m | `lab-readiness-beginner` |
| [labs/07-readiness-probe/intermediate/](labs/07-readiness-probe/intermediate/) | Readiness Probe | Intermediate | 8m | `lab-readiness-intermediate` |
| [labs/07-readiness-probe/advanced/](labs/07-readiness-probe/advanced/) | Readiness Probe | Advanced | 10m | `lab-readiness-advanced` |
| [labs/08-liveness-probe/beginner/](labs/08-liveness-probe/beginner/) | Liveness Probe | Beginner | 7m | `lab-liveness-beginner` |
| [labs/08-liveness-probe/intermediate/](labs/08-liveness-probe/intermediate/) | Liveness Probe | Intermediate | 8m | `lab-liveness-intermediate` |
| [labs/08-liveness-probe/advanced/](labs/08-liveness-probe/advanced/) | Liveness Probe | Advanced | 9m | `lab-liveness-advanced` |
| [labs/09-startup-probe/beginner/](labs/09-startup-probe/beginner/) | Startup Probe | Beginner | 7m | `lab-startup-beginner` |
| [labs/09-startup-probe/intermediate/](labs/09-startup-probe/intermediate/) | Startup Probe | Intermediate | 9m | `lab-startup-intermediate` |
| [labs/09-startup-probe/advanced/](labs/09-startup-probe/advanced/) | Startup Probe | Advanced | 10m | `lab-startup-advanced` |
| [labs/10-multi-container/beginner/](labs/10-multi-container/beginner/) | Multi-container Pods | Beginner | 8m | `lab-multi-beginner` |
| [labs/10-multi-container/intermediate/](labs/10-multi-container/intermediate/) | Multi-container Pods | Intermediate | 9m | `lab-multi-intermediate` |
| [labs/10-multi-container/advanced/](labs/10-multi-container/advanced/) | Multi-container Pods | Advanced | 10m | `lab-multi-advanced` |
| [labs/11-init-containers/beginner/](labs/11-init-containers/beginner/) | Init Containers | Beginner | 7m | `lab-init-beginner` |
| [labs/11-init-containers/intermediate/](labs/11-init-containers/intermediate/) | Init Containers | Intermediate | 9m | `lab-init-intermediate` |
| [labs/11-init-containers/advanced/](labs/11-init-containers/advanced/) | Init Containers | Advanced | 10m | `lab-init-advanced` |
| [labs/12-jobs/beginner/](labs/12-jobs/beginner/) | Jobs | Beginner | 6m | `lab-jobs-beginner` |
| [labs/12-jobs/intermediate/](labs/12-jobs/intermediate/) | Jobs | Intermediate | 8m | `lab-jobs-intermediate` |
| [labs/12-jobs/advanced/](labs/12-jobs/advanced/) | Jobs | Advanced | 9m | `lab-jobs-advanced` |
| [labs/13-cronjobs/beginner/](labs/13-cronjobs/beginner/) | CronJobs | Beginner | 6m | `lab-cron-beginner` |
| [labs/13-cronjobs/intermediate/](labs/13-cronjobs/intermediate/) | CronJobs | Intermediate | 8m | `lab-cron-intermediate` |
| [labs/13-cronjobs/advanced/](labs/13-cronjobs/advanced/) | CronJobs | Advanced | 8m | `lab-cron-advanced` |
| [labs/14-pvc/beginner/](labs/14-pvc/beginner/) | PVC | Beginner | 6m | `lab-pvc-beginner` |
| [labs/14-pvc/intermediate/](labs/14-pvc/intermediate/) | PVC | Intermediate | 8m | `lab-pvc-intermediate` |
| [labs/14-pvc/advanced/](labs/14-pvc/advanced/) | PVC | Advanced | 10m | `lab-pvc-advanced` |

### Troubleshooting labs

| Path | Focus | Est. | Namespace |
|------|-------|------|-----------|
| [troubleshooting/ts-01-pod-imagepull/](troubleshooting/ts-01-pod-imagepull/) | Pod / image | 10m | `ts-pod-imagepull` |
| [troubleshooting/ts-02-pod-crashloop/](troubleshooting/ts-02-pod-crashloop/) | Pod / crashloop | 12m | `ts-pod-crashloop` |
| [troubleshooting/ts-03-pod-pending-nodeselector/](troubleshooting/ts-03-pod-pending-nodeselector/) | Pod / scheduling | 11m | `ts-pod-pending` |
| [troubleshooting/ts-04-deploy-selector-mismatch/](troubleshooting/ts-04-deploy-selector-mismatch/) | Deployment / selector | 11m | `ts-deploy-selector` |
| [troubleshooting/ts-05-deploy-bad-image/](troubleshooting/ts-05-deploy-bad-image/) | Deployment / rollout | 10m | `ts-deploy-image` |
| [troubleshooting/ts-06-deploy-impossible-resources/](troubleshooting/ts-06-deploy-impossible-resources/) | Deployment / resources | 12m | `ts-deploy-resources` |
| [troubleshooting/ts-07-deploy-paused-rollout/](troubleshooting/ts-07-deploy-paused-rollout/) | Deployment / rollout | 10m | `ts-deploy-paused` |
| [troubleshooting/ts-08-cm-missing-key/](troubleshooting/ts-08-cm-missing-key/) | ConfigMap / key | 11m | `ts-cm-missing-key` |
| [troubleshooting/ts-09-cm-wrong-name/](troubleshooting/ts-09-cm-wrong-name/) | ConfigMap / reference | 10m | `ts-cm-wrong-name` |
| [troubleshooting/ts-10-cm-wrong-mountpath/](troubleshooting/ts-10-cm-wrong-mountpath/) | ConfigMap / volume | 11m | `ts-cm-mountpath` |
| [troubleshooting/ts-11-secret-wrong-key/](troubleshooting/ts-11-secret-wrong-key/) | Secret / key | 10m | `ts-secret-key` |
| [troubleshooting/ts-12-secret-missing/](troubleshooting/ts-12-secret-missing/) | Secret / missing | 11m | `ts-secret-missing` |
| [troubleshooting/ts-13-secret-volume-path/](troubleshooting/ts-13-secret-volume-path/) | Secret / volume | 11m | `ts-secret-path` |
| [troubleshooting/ts-14-svc-selector/](troubleshooting/ts-14-svc-selector/) | Service / selector | 11m | `ts-svc-selector` |
| [troubleshooting/ts-15-svc-targetport/](troubleshooting/ts-15-svc-targetport/) | Service / targetPort | 10m | `ts-svc-targetport` |
| [troubleshooting/ts-16-svc-nodeport-range/](troubleshooting/ts-16-svc-nodeport-range/) | Service / NodePort | 10m | `ts-svc-nodeport` |
| [troubleshooting/ts-17-ing-wrong-backend/](troubleshooting/ts-17-ing-wrong-backend/) | Ingress / backend | 11m | `ts-ing-backend` |
| [troubleshooting/ts-18-ing-wrong-port/](troubleshooting/ts-18-ing-wrong-port/) | Ingress / port | 10m | `ts-ing-port` |
| [troubleshooting/ts-19-ing-pathtype/](troubleshooting/ts-19-ing-pathtype/) | Ingress / path | 10m | `ts-ing-path` |
| [troubleshooting/ts-20-probe-aggressive-liveness/](troubleshooting/ts-20-probe-aggressive-liveness/) | Probes / liveness | 12m | `ts-probe-liveness` |
| [troubleshooting/ts-21-probe-readiness-path/](troubleshooting/ts-21-probe-readiness-path/) | Probes / readiness | 11m | `ts-probe-readiness` |
| [troubleshooting/ts-22-probe-startup-short/](troubleshooting/ts-22-probe-startup-short/) | Probes / startup | 12m | `ts-probe-startup` |
| [troubleshooting/ts-23-probe-wrong-port/](troubleshooting/ts-23-probe-wrong-port/) | Probes / port | 10m | `ts-probe-port` |
| [troubleshooting/ts-24-multi-volume-path/](troubleshooting/ts-24-multi-volume-path/) | Multi-container / volume | 11m | `ts-multi-path` |
| [troubleshooting/ts-25-multi-volume-name/](troubleshooting/ts-25-multi-volume-name/) | Multi-container / volume name | 10m | `ts-multi-name` |
| [troubleshooting/ts-26-multi-dup-name/](troubleshooting/ts-26-multi-dup-name/) | Multi-container / names | 10m | `ts-multi-dup` |
| [troubleshooting/ts-27-init-never-completes/](troubleshooting/ts-27-init-never-completes/) | Init / completion | 11m | `ts-init-stuck` |
| [troubleshooting/ts-28-init-wrong-volume/](troubleshooting/ts-28-init-wrong-volume/) | Init / volume | 12m | `ts-init-volume` |
| [troubleshooting/ts-29-init-bad-image/](troubleshooting/ts-29-init-bad-image/) | Init / image | 10m | `ts-init-image` |
| [troubleshooting/ts-30-job-failing-command/](troubleshooting/ts-30-job-failing-command/) | Jobs / command | 11m | `ts-job-fail` |
| [troubleshooting/ts-31-job-restartpolicy/](troubleshooting/ts-31-job-restartpolicy/) | Jobs / restartPolicy | 10m | `ts-job-restart` |
| [troubleshooting/ts-32-job-stuck-running/](troubleshooting/ts-32-job-stuck-running/) | Jobs / completion | 11m | `ts-job-running` |
| [troubleshooting/ts-33-cron-bad-schedule/](troubleshooting/ts-33-cron-bad-schedule/) | CronJobs / schedule | 10m | `ts-cron-schedule` |
| [troubleshooting/ts-34-cron-suspended/](troubleshooting/ts-34-cron-suspended/) | CronJobs / suspend | 9m | `ts-cron-suspend` |
| [troubleshooting/ts-35-cron-bad-restartpolicy/](troubleshooting/ts-35-cron-bad-restartpolicy/) | CronJobs / template | 10m | `ts-cron-restart` |
| [troubleshooting/ts-36-pvc-wrong-claim/](troubleshooting/ts-36-pvc-wrong-claim/) | PVC / claim | 11m | `ts-pvc-claim` |
| [troubleshooting/ts-37-pvc-bad-storageclass/](troubleshooting/ts-37-pvc-bad-storageclass/) | PVC / storageClass | 12m | `ts-pvc-sc` |
| [troubleshooting/ts-38-pvc-deploy-claim/](troubleshooting/ts-38-pvc-deploy-claim/) | PVC / deployment | 11m | `ts-pvc-deploy` |
| [troubleshooting/ts-39-quota-requests/](troubleshooting/ts-39-quota-requests/) | General / ResourceQuota | 13m | `ts-quota-requests` |
| [troubleshooting/ts-40-limitrange-max/](troubleshooting/ts-40-limitrange-max/) | General / LimitRange | 12m | `ts-limitrange` |
| [troubleshooting/ts-41-quota-podcount/](troubleshooting/ts-41-quota-podcount/) | General / ResourceQuota | 11m | `ts-quota-pods` |
| [troubleshooting/ts-42-missing-sa/](troubleshooting/ts-42-missing-sa/) | General / ServiceAccount | 11m | `ts-missing-sa` |
| [troubleshooting/ts-43-scaled-to-zero/](troubleshooting/ts-43-scaled-to-zero/) | General / scale | 10m | `ts-scaled-zero` |

<!-- LAB_INDEX -->
