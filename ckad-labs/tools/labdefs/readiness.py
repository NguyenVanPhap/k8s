"""Progressive labs: Readiness Probe."""

from __future__ import annotations

from .common import NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Readiness Probe"
TDIR = "07-readiness-probe"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Readiness Probe (Beginner): HTTP GET readiness",
        namespace="lab-readiness-beginner",
        est_minutes=7,
        scenario=dd(
            f"""
            In namespace `lab-readiness-beginner`, create a Pod `web`
            (image `{NGINX}`, port 80, label `app=web`) with an HTTP readiness
            probe: GET `/` on port `80`, `initialDelaySeconds: 3`,
            `periodSeconds: 5`.
            """
        ),
        requirements=[
            Req("Pod `web` has a readiness probe", "probe_set pod web readiness"),
            Req("Readiness probe is HTTP GET / on port 80",
                dd(
                    """
                    field_eq pod web '{.spec.containers[0].readinessProbe.httpGet.path}' '/' \\
                      && field_eq pod web '{.spec.containers[0].readinessProbe.httpGet.port}' '80'
                    """
                )),
            Req("Pod `web` is Ready", "pod_ready web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: lab-readiness-beginner
              labels:
                app: web
            spec:
              containers:
              - name: web
                image: {NGINX}
                ports:
                - containerPort: 80
                readinessProbe:
                  httpGet:
                    path: /
                    port: 80
                  initialDelaySeconds: 3
                  periodSeconds: 5
            """
        ),
        hints=[
            "Add `readinessProbe.httpGet` to the container.",
            "Readiness gates traffic; it does not restart the container.",
            "`kubectl explain pod.spec.containers.readinessProbe`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Readiness Probe (Intermediate): exec readiness gate",
        namespace="lab-readiness-intermediate",
        est_minutes=8,
        scenario=dd(
            f"""
            In namespace `lab-readiness-intermediate`, create a Pod `gate`
            (image `{NGINX}`, label `app=gate`) whose readiness depends on a
            file: an `exec` readiness probe runs
            `cat /tmp/ready`, with `periodSeconds: 5`. The Pod's container
            should create `/tmp/ready` after 5 seconds using
            `command: ["sh","-c","sleep 5 && touch /tmp/ready && nginx -g 'daemon off;'"]`.
            """
        ),
        requirements=[
            Req("Readiness probe uses exec `cat /tmp/ready`",
                "field_contains pod gate '{.spec.containers[0].readinessProbe.exec.command[*]}' '/tmp/ready'"),
            Req("Pod `gate` eventually becomes Ready", "pod_ready gate"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: gate
              namespace: lab-readiness-intermediate
              labels:
                app: gate
            spec:
              containers:
              - name: gate
                image: {NGINX}
                command: ["sh","-c","sleep 5 && touch /tmp/ready && nginx -g 'daemon off;'"]
                readinessProbe:
                  exec:
                    command: ["cat","/tmp/ready"]
                  periodSeconds: 5
            """
        ),
        hints=[
            "An `exec` probe passes when the command exits 0.",
            "`cat /tmp/ready` fails until the file exists.",
            "Give the probe time via `periodSeconds`; readiness will flip once the file appears.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Readiness Probe (Advanced): gate Service endpoints",
        namespace="lab-readiness-advanced",
        est_minutes=10,
        scenario=dd(
            f"""
            In namespace `lab-readiness-advanced`:

            1. Create a Deployment `web` (image `{NGINX}`, 2 replicas,
               label `app=web`, port 80) with an HTTP readiness probe on `/`
               port 80.
            2. Create a ClusterIP Service `web` selecting `app=web` on port 80.

            Because readiness passes, the Service must show endpoints.
            """
        ),
        requirements=[
            Req("Deployment `web` has a readiness probe",
                "probe_set deployment web readiness"),
            Req("Deployment `web` is available", "deploy_available web"),
            Req("Service `web` selects app=web and has endpoints",
                dd(
                    """
                    field_eq service web '{.spec.selector.app}' 'web' \\
                      && endpoints_present web
                    """
                )),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-readiness-advanced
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
                    ports:
                    - containerPort: 80
                    readinessProbe:
                      httpGet:
                        path: /
                        port: 80
                      initialDelaySeconds: 3
                      periodSeconds: 5
            """,
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web
              namespace: lab-readiness-advanced
            spec:
              selector:
                app: web
              ports:
              - port: 80
                targetPort: 80
            """
        ),
        hints=[
            "Only Ready Pods are added to a Service's endpoints.",
            "If endpoints are empty, check whether the readiness probe is passing.",
            "`kubectl -n lab-readiness-advanced get endpoints web`.",
        ],
    ),
]
