"""Progressive labs: Startup Probe."""

from __future__ import annotations

from .common import BUSYBOX, NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Startup Probe"
TDIR = "09-startup-probe"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Startup Probe (Beginner): HTTP startup probe",
        namespace="lab-startup-beginner",
        est_minutes=7,
        scenario=dd(
            f"""
            In namespace `lab-startup-beginner`, create a Pod `web`
            (image `{NGINX}`, port 80, label `app=web`) with an HTTP startup
            probe: GET `/` on port `80`, `failureThreshold: 30`,
            `periodSeconds: 5` (allowing up to ~150s to start).
            """
        ),
        requirements=[
            Req("Pod `web` has a startup probe", "probe_set pod web startup"),
            Req("Startup probe is HTTP GET / on port 80 with failureThreshold 30",
                dd(
                    """
                    field_eq pod web '{.spec.containers[0].startupProbe.httpGet.path}' '/' \\
                      && field_eq pod web '{.spec.containers[0].startupProbe.failureThreshold}' '30'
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
              namespace: lab-startup-beginner
              labels:
                app: web
            spec:
              containers:
              - name: web
                image: {NGINX}
                ports:
                - containerPort: 80
                startupProbe:
                  httpGet:
                    path: /
                    port: 80
                  failureThreshold: 30
                  periodSeconds: 5
            """
        ),
        hints=[
            "Startup probes protect slow-starting containers from liveness kills.",
            "Max startup time ~= failureThreshold * periodSeconds.",
            "`kubectl explain pod.spec.containers.startupProbe`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Startup Probe (Intermediate): protect a slow starter",
        namespace="lab-startup-intermediate",
        est_minutes=9,
        scenario=dd(
            f"""
            In namespace `lab-startup-intermediate`, create a Pod `slow`
            (image `{BUSYBOX}`, label `app=slow`) that takes ~15s to be ready.
            Use command
            `["sh","-c","sleep 15 && touch /tmp/up && sleep 3600"]` with:

            - a startup `exec` probe `test -f /tmp/up`,
              `failureThreshold: 10`, `periodSeconds: 3`
            - a liveness `exec` probe `test -f /tmp/up`, `periodSeconds: 10`

            The Pod must stay up with 0 restarts (startup gates liveness).
            """
        ),
        requirements=[
            Req("Startup probe checks /tmp/up",
                "field_contains pod slow '{.spec.containers[0].startupProbe.exec.command[*]}' '/tmp/up'"),
            Req("Liveness probe checks /tmp/up",
                "field_contains pod slow '{.spec.containers[0].livenessProbe.exec.command[*]}' '/tmp/up'"),
            Req("Pod `slow` Running with 0 restarts",
                "pod_running slow && restarts_zero 'app=slow'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: slow
              namespace: lab-startup-intermediate
              labels:
                app: slow
            spec:
              containers:
              - name: slow
                image: {BUSYBOX}
                command: ["sh","-c","sleep 15 && touch /tmp/up && sleep 3600"]
                startupProbe:
                  exec:
                    command: ["test","-f","/tmp/up"]
                  failureThreshold: 10
                  periodSeconds: 3
                livenessProbe:
                  exec:
                    command: ["test","-f","/tmp/up"]
                  periodSeconds: 10
            """
        ),
        hints=[
            "While the startup probe runs, liveness/readiness are disabled.",
            "Startup budget (failureThreshold*periodSeconds) must exceed the 15s start.",
            "Both probes can share the same exec check here.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Startup Probe (Advanced): all three probes together",
        namespace="lab-startup-advanced",
        est_minutes=10,
        scenario=dd(
            f"""
            In namespace `lab-startup-advanced`, create a Deployment `web`
            (image `{NGINX}`, 1 replica, label `app=web`, port 80) with all
            three probes on port 80:

            - startupProbe: httpGet `/`, `failureThreshold: 30`, `periodSeconds: 2`
            - readinessProbe: httpGet `/`, `periodSeconds: 5`
            - livenessProbe: tcpSocket port 80, `periodSeconds: 10`

            The Deployment must be available with 0 restarts.
            """
        ),
        requirements=[
            Req("Deployment `web` has startup, readiness and liveness probes",
                dd(
                    """
                    probe_set deployment web startup \\
                      && probe_set deployment web readiness \\
                      && probe_set deployment web liveness
                    """
                )),
            Req("Deployment `web` is available", "deploy_available web"),
            Req("`web` Pods have 0 restarts", "restarts_zero 'app=web'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-startup-advanced
            spec:
              replicas: 1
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
                    startupProbe:
                      httpGet:
                        path: /
                        port: 80
                      failureThreshold: 30
                      periodSeconds: 2
                    readinessProbe:
                      httpGet:
                        path: /
                        port: 80
                      periodSeconds: 5
                    livenessProbe:
                      tcpSocket:
                        port: 80
                      periodSeconds: 10
            """
        ),
        hints=[
            "Order of effect: startup gates the others until it first succeeds.",
            "Mix probe types: httpGet for startup/readiness, tcpSocket for liveness.",
            "Validate with `kubectl describe` - watch the probe events.",
        ],
    ),
]
