"""Progressive labs: Liveness Probe."""

from __future__ import annotations

from .common import BUSYBOX, NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Liveness Probe"
TDIR = "08-liveness-probe"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Liveness Probe (Beginner): HTTP liveness",
        namespace="lab-liveness-beginner",
        est_minutes=7,
        scenario=dd(
            f"""
            In namespace `lab-liveness-beginner`, create a Pod `web`
            (image `{NGINX}`, port 80, label `app=web`) with an HTTP liveness
            probe: GET `/` on port `80`, `initialDelaySeconds: 5`,
            `periodSeconds: 10`. The Pod must run with 0 restarts.
            """
        ),
        requirements=[
            Req("Pod `web` has a liveness probe", "probe_set pod web liveness"),
            Req("Liveness probe is HTTP GET / on port 80",
                dd(
                    """
                    field_eq pod web '{.spec.containers[0].livenessProbe.httpGet.path}' '/' \\
                      && field_eq pod web '{.spec.containers[0].livenessProbe.httpGet.port}' '80'
                    """
                )),
            Req("Pod `web` is Running with 0 restarts",
                dd(
                    """
                    pod_running web && restarts_zero 'app=web'
                    """
                )),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: lab-liveness-beginner
              labels:
                app: web
            spec:
              containers:
              - name: web
                image: {NGINX}
                ports:
                - containerPort: 80
                livenessProbe:
                  httpGet:
                    path: /
                    port: 80
                  initialDelaySeconds: 5
                  periodSeconds: 10
            """
        ),
        hints=[
            "Liveness restarts the container when it fails repeatedly.",
            "Point it at a path the server actually serves (`/`).",
            "`kubectl explain pod.spec.containers.livenessProbe`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Liveness Probe (Intermediate): exec with thresholds",
        namespace="lab-liveness-intermediate",
        est_minutes=8,
        scenario=dd(
            f"""
            In namespace `lab-liveness-intermediate`, create a Pod `health`
            (image `{BUSYBOX}`, label `app=health`, command
            `["sh","-c","touch /tmp/alive; sleep 3600"]`) with an `exec`
            liveness probe running `test -f /tmp/alive`, with
            `periodSeconds: 10`, `failureThreshold: 3`. It must stay up with 0
            restarts.
            """
        ),
        requirements=[
            Req("Liveness probe uses exec `test -f /tmp/alive`",
                "field_contains pod health '{.spec.containers[0].livenessProbe.exec.command[*]}' '/tmp/alive'"),
            Req("Liveness failureThreshold is 3",
                "field_eq pod health '{.spec.containers[0].livenessProbe.failureThreshold}' '3'"),
            Req("Pod `health` Running with 0 restarts",
                "pod_running health && restarts_zero 'app=health'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: health
              namespace: lab-liveness-intermediate
              labels:
                app: health
            spec:
              containers:
              - name: health
                image: {BUSYBOX}
                command: ["sh","-c","touch /tmp/alive; sleep 3600"]
                livenessProbe:
                  exec:
                    command: ["test","-f","/tmp/alive"]
                  periodSeconds: 10
                  failureThreshold: 3
            """
        ),
        hints=[
            "`failureThreshold` is how many consecutive fails before a restart.",
            "`test -f` returns 0 while the file exists.",
            "Keep `periodSeconds` reasonable so the probe isn't too aggressive.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Liveness Probe (Advanced): TCP liveness on a Deployment",
        namespace="lab-liveness-advanced",
        est_minutes=9,
        scenario=dd(
            f"""
            In namespace `lab-liveness-advanced`, create a Deployment `web`
            (image `{NGINX}`, 2 replicas, label `app=web`, port 80) with a
            **TCP** liveness probe on port `80`, `initialDelaySeconds: 10`,
            `periodSeconds: 15`. The Deployment must be available with 0
            restarts.
            """
        ),
        requirements=[
            Req("Deployment `web` has a TCP liveness probe on port 80",
                "field_eq deployment web '{.spec.template.spec.containers[0].livenessProbe.tcpSocket.port}' '80'"),
            Req("Deployment `web` is available", "deploy_available web"),
            Req("`web` Pods have 0 restarts", "restarts_zero 'app=web'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-liveness-advanced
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
                    livenessProbe:
                      tcpSocket:
                        port: 80
                      initialDelaySeconds: 10
                      periodSeconds: 15
            """
        ),
        hints=[
            "A TCP probe just checks the port accepts a connection.",
            "Use `livenessProbe.tcpSocket.port`.",
            "Give `initialDelaySeconds` enough time for nginx to bind port 80.",
        ],
    ),
]
