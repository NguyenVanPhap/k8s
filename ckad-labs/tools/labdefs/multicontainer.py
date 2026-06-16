"""Progressive labs: Multi-container Pods."""

from __future__ import annotations

from .common import BUSYBOX, NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Multi-container Pods"
TDIR = "10-multi-container"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Multi-container (Beginner): Sidecar sharing emptyDir",
        namespace="lab-multi-beginner",
        est_minutes=8,
        scenario=dd(
            f"""
            In namespace `lab-multi-beginner`, create a Pod `pair`
            (label `app=pair`) with two containers sharing an `emptyDir`
            volume `shared` mounted at `/data` in both:

            - `writer` (`{BUSYBOX}`): `["sh","-c","echo hi > /data/msg; sleep 3600"]`
            - `reader` (`{BUSYBOX}`): `["sh","-c","sleep 3600"]`
            """
        ),
        requirements=[
            Req("Pod `pair` has containers writer and reader",
                dd(
                    """
                    field_contains pod pair '{.spec.containers[*].name}' 'writer' \\
                      && field_contains pod pair '{.spec.containers[*].name}' 'reader'
                    """
                )),
            Req("Both containers mount shared at /data",
                dd(
                    """
                    field_eq pod pair '{.spec.containers[?(@.name=="writer")].volumeMounts[0].mountPath}' '/data' \\
                      && field_eq pod pair '{.spec.containers[?(@.name=="reader")].volumeMounts[0].mountPath}' '/data'
                    """
                )),
            Req("Pod `pair` is Ready (2/2)", "containers_ready pair 2"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: pair
              namespace: lab-multi-beginner
              labels:
                app: pair
            spec:
              containers:
              - name: writer
                image: {BUSYBOX}
                command: ["sh","-c","echo hi > /data/msg; sleep 3600"]
                volumeMounts:
                - name: shared
                  mountPath: /data
              - name: reader
                image: {BUSYBOX}
                command: ["sh","-c","sleep 3600"]
                volumeMounts:
                - name: shared
                  mountPath: /data
              volumes:
              - name: shared
                emptyDir: {{}}
            """
        ),
        hints=[
            "Both containers must reference the same volume name and mountPath.",
            "`emptyDir: {}` is an ephemeral shared scratch volume.",
            "`kubectl explain pod.spec.volumes.emptyDir`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Multi-container (Intermediate): Log sidecar",
        namespace="lab-multi-intermediate",
        est_minutes=9,
        scenario=dd(
            f"""
            In namespace `lab-multi-intermediate`, create a Pod `web`
            (label `app=web`) with:

            - main container `app` (`{NGINX}`, port 80) mounting emptyDir
              `logs` at `/var/log/app`
            - sidecar `shipper` (`{BUSYBOX}`,
              `["sh","-c","tail -F /var/log/app/access.log 2>/dev/null || sleep 3600"]`)
              mounting the same `logs` volume at `/var/log/app`

            Both containers must be Ready (2/2).
            """
        ),
        requirements=[
            Req("Pod `web` has containers app and shipper",
                dd(
                    """
                    field_contains pod web '{.spec.containers[*].name}' 'app' \\
                      && field_contains pod web '{.spec.containers[*].name}' 'shipper'
                    """
                )),
            Req("Both containers mount logs at /var/log/app",
                dd(
                    """
                    field_eq pod web '{.spec.containers[?(@.name=="app")].volumeMounts[?(@.name=="logs")].mountPath}' '/var/log/app' \\
                      && field_eq pod web '{.spec.containers[?(@.name=="shipper")].volumeMounts[?(@.name=="logs")].mountPath}' '/var/log/app'
                    """
                )),
            Req("Pod `web` is Ready (2/2)", "containers_ready web 2"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: lab-multi-intermediate
              labels:
                app: web
            spec:
              containers:
              - name: app
                image: {NGINX}
                ports:
                - containerPort: 80
                volumeMounts:
                - name: logs
                  mountPath: /var/log/app
              - name: shipper
                image: {BUSYBOX}
                command: ["sh","-c","tail -F /var/log/app/access.log 2>/dev/null || sleep 3600"]
                volumeMounts:
                - name: logs
                  mountPath: /var/log/app
              volumes:
              - name: logs
                emptyDir: {{}}
            """
        ),
        hints=[
            "The sidecar pattern shares a volume to process the main container's output.",
            "Both volumeMounts use the same volume name `logs`.",
            "Check readiness with `kubectl get pod web` (expect 2/2).",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Multi-container (Advanced): Ambassador + resource splits",
        namespace="lab-multi-advanced",
        est_minutes=10,
        scenario=dd(
            f"""
            In namespace `lab-multi-advanced`, create a Pod `proxyapp`
            (label `app=proxyapp`) with two containers:

            - `app` (`{BUSYBOX}`, `["sh","-c","sleep 3600"]`) with requests
              `cpu=50m, memory=32Mi`
            - `proxy` (`{NGINX}`, port 80) with requests `cpu=25m, memory=16Mi`

            Both containers must be Ready (2/2).
            """
        ),
        requirements=[
            Req("Container `app` requests cpu=50m, memory=32Mi",
                dd(
                    """
                    field_eq pod proxyapp '{.spec.containers[?(@.name=="app")].resources.requests.cpu}' '50m' \\
                      && field_eq pod proxyapp '{.spec.containers[?(@.name=="app")].resources.requests.memory}' '32Mi'
                    """
                )),
            Req("Container `proxy` requests cpu=25m, memory=16Mi",
                dd(
                    """
                    field_eq pod proxyapp '{.spec.containers[?(@.name=="proxy")].resources.requests.cpu}' '25m' \\
                      && field_eq pod proxyapp '{.spec.containers[?(@.name=="proxy")].resources.requests.memory}' '16Mi'
                    """
                )),
            Req("Pod `proxyapp` is Ready (2/2)", "containers_ready proxyapp 2"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: proxyapp
              namespace: lab-multi-advanced
              labels:
                app: proxyapp
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","sleep 3600"]
                resources:
                  requests:
                    cpu: 50m
                    memory: 32Mi
              - name: proxy
                image: {NGINX}
                ports:
                - containerPort: 80
                resources:
                  requests:
                    cpu: 25m
                    memory: 16Mi
            """
        ),
        hints=[
            "Each container has its own `resources` block.",
            "The Pod's effective request is the sum of its containers.",
            "Verify with `kubectl describe pod proxyapp`.",
        ],
    ),
]
