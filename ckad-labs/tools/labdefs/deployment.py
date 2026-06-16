"""Progressive labs: Deployment."""

from __future__ import annotations

from .common import NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Deployment"
TDIR = "02-deployment"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Deployment (Beginner): Create and scale",
        namespace="lab-deploy-beginner",
        est_minutes=6,
        scenario=dd(
            f"""
            In namespace `lab-deploy-beginner`, create a Deployment named `web`
            using image `{NGINX}` with `2` replicas and label `app=web` on the
            Pods. Then scale it to `4` replicas.
            """
        ),
        requirements=[
            Req("Deployment `web` exists", "res_exists deployment web"),
            Req("Deployment `web` uses image " + NGINX,
                f"field_eq deployment web '{{.spec.template.spec.containers[0].image}}' '{NGINX}'"),
            Req("Deployment `web` is scaled to 4 replicas",
                "field_eq deployment web '{.spec.replicas}' '4'"),
            Req("Deployment `web` is fully available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-deploy-beginner
              labels:
                app: web
            spec:
              replicas: 4
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        imperative=[
            "kubectl -n lab-deploy-beginner create deployment web --image=nginx:1.27 --replicas=2",
            "kubectl -n lab-deploy-beginner scale deployment web --replicas=4",
        ],
        hints=[
            "`kubectl create deployment` makes the Deployment; `kubectl scale` changes replicas.",
            "Verify with `kubectl -n lab-deploy-beginner get deploy web`.",
            "Declarative: set `spec.replicas: 4` and `kubectl apply -f`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Deployment (Intermediate): Rolling update of the image",
        namespace="lab-deploy-intermediate",
        est_minutes=8,
        scenario=dd(
            f"""
            A Deployment `web` (image `nginx:1.25`, 3 replicas) already runs in
            namespace `lab-deploy-intermediate` (see `setup.sh`).

            Perform a rolling update so the container image becomes `{NGINX}`,
            and confirm the rollout completes. Do not change the replica count.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-deploy-intermediate
              labels:
                app: web
            spec:
              replicas: 3
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: nginx:1.25
            """
        ),
        requirements=[
            Req("Deployment `web` now uses image " + NGINX,
                f"field_eq deployment web '{{.spec.template.spec.containers[0].image}}' '{NGINX}'"),
            Req("Deployment `web` still has 3 replicas",
                "field_eq deployment web '{.spec.replicas}' '3'"),
            Req("Deployment `web` is fully available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-deploy-intermediate
              labels:
                app: web
            spec:
              replicas: 3
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        imperative=[
            "kubectl -n lab-deploy-intermediate set image deployment/web web=nginx:1.27",
            "kubectl -n lab-deploy-intermediate rollout status deployment/web",
        ],
        hints=[
            "`kubectl set image deployment/web web=nginx:1.27` triggers a rolling update.",
            "Watch it with `kubectl rollout status deployment/web`.",
            "The container name is `web` - that's the `<container>=<image>` key for set image.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Deployment (Advanced): Rollout undo and update strategy",
        namespace="lab-deploy-advanced",
        est_minutes=10,
        scenario=dd(
            f"""
            A Deployment `web` runs in namespace `lab-deploy-advanced`. A bad
            update set the image to `nginx:does-not-exist` (see `setup.sh`),
            so the new ReplicaSet cannot become ready.

            1. Roll back to the previous working revision (image `{NGINX}`).
            2. Set the update strategy to `RollingUpdate` with
               `maxSurge: 1` and `maxUnavailable: 0`.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-deploy-advanced
              labels:
                app: web
              annotations:
                kubernetes.io/change-cause: "good image"
            spec:
              replicas: 2
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        setup_commands=[
            "kubectl -n lab-deploy-advanced rollout status deployment/web --timeout=90s || true",
            "kubectl -n lab-deploy-advanced set image deployment/web web=nginx:does-not-exist",
            "sleep 3",
        ],
        requirements=[
            Req("Deployment `web` image restored to " + NGINX,
                f"field_eq deployment web '{{.spec.template.spec.containers[0].image}}' '{NGINX}'"),
            Req("Strategy is RollingUpdate with maxSurge=1, maxUnavailable=0",
                dd(
                    """
                    field_eq deployment web '{.spec.strategy.type}' 'RollingUpdate' \\
                      && field_eq deployment web '{.spec.strategy.rollingUpdate.maxSurge}' '1' \\
                      && field_eq deployment web '{.spec.strategy.rollingUpdate.maxUnavailable}' '0'
                    """
                )),
            Req("Deployment `web` is fully available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-deploy-advanced
              labels:
                app: web
            spec:
              replicas: 2
              strategy:
                type: RollingUpdate
                rollingUpdate:
                  maxSurge: 1
                  maxUnavailable: 0
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        imperative=[
            "kubectl -n lab-deploy-advanced rollout undo deployment/web",
            "kubectl -n lab-deploy-advanced patch deployment web --type=merge -p '{\"spec\":{\"strategy\":{\"type\":\"RollingUpdate\",\"rollingUpdate\":{\"maxSurge\":1,\"maxUnavailable\":0}}}}'",
        ],
        hints=[
            "`kubectl rollout history deployment/web` shows revisions; `rollout undo` reverts.",
            "After undo, confirm the image with `kubectl get deploy web -o jsonpath='{.spec.template.spec.containers[0].image}'`.",
            "Edit `spec.strategy.rollingUpdate` (maxSurge/maxUnavailable) via `kubectl edit` or apply solution.yaml.",
        ],
    ),
]
