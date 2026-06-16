"""Progressive labs: Service."""

from __future__ import annotations

from .common import NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Service"
TDIR = "05-service"


def _deploy(ns: str, name: str = "web") -> str:
    return yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {name}
          namespace: {ns}
        spec:
          replicas: 2
          selector:
            matchLabels:
              app: {name}
          template:
            metadata:
              labels:
                app: {name}
            spec:
              containers:
              - name: web
                image: {NGINX}
                ports:
                - containerPort: 80
        """
    )


LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Service (Beginner): Expose a Deployment with ClusterIP",
        namespace="lab-svc-beginner",
        est_minutes=6,
        scenario=dd(
            """
            A Deployment `web` (label `app=web`, container port `80`) already
            runs in namespace `lab-svc-beginner` (see `setup.sh`).

            Create a `ClusterIP` Service `web` that selects `app=web` and
            exposes `port: 80` to `targetPort: 80`. It must have endpoints.
            """
        ),
        setup_yaml=_deploy("lab-svc-beginner"),
        requirements=[
            Req("Service `web` is ClusterIP selecting app=web",
                dd(
                    """
                    field_eq service web '{.spec.type}' 'ClusterIP' \\
                      && field_eq service web '{.spec.selector.app}' 'web'
                    """
                )),
            Req("Service `web` exposes port 80 -> targetPort 80",
                dd(
                    """
                    field_eq service web '{.spec.ports[0].port}' '80' \\
                      && field_eq service web '{.spec.ports[0].targetPort}' '80'
                    """
                )),
            Req("Service `web` has at least one endpoint", "endpoints_present web"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web
              namespace: lab-svc-beginner
            spec:
              type: ClusterIP
              selector:
                app: web
              ports:
              - port: 80
                targetPort: 80
            """
        ),
        imperative=[
            "kubectl -n lab-svc-beginner expose deployment web --name=web --port=80 --target-port=80",
        ],
        hints=[
            "`kubectl expose deployment web --port=80 --target-port=80` is fastest.",
            "Confirm endpoints with `kubectl -n lab-svc-beginner get endpoints web`.",
            "No endpoints usually means the selector doesn't match Pod labels.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Service (Intermediate): NodePort service",
        namespace="lab-svc-intermediate",
        est_minutes=7,
        scenario=dd(
            """
            A Deployment `web` (label `app=web`, port `80`) runs in namespace
            `lab-svc-intermediate`.

            Create a `NodePort` Service `web-np` selecting `app=web`, with
            `port: 80`, `targetPort: 80`, and `nodePort: 30080`.
            """
        ),
        setup_yaml=_deploy("lab-svc-intermediate"),
        requirements=[
            Req("Service `web-np` is type NodePort",
                "field_eq service web-np '{.spec.type}' 'NodePort'"),
            Req("Service `web-np` nodePort is 30080",
                "field_eq service web-np '{.spec.ports[0].nodePort}' '30080'"),
            Req("Service `web-np` has at least one endpoint",
                "endpoints_present web-np"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web-np
              namespace: lab-svc-intermediate
            spec:
              type: NodePort
              selector:
                app: web
              ports:
              - port: 80
                targetPort: 80
                nodePort: 30080
            """
        ),
        imperative=[
            "kubectl -n lab-svc-intermediate create service nodeport web-np --tcp=80:80 --node-port=30080 # then set selector app=web",
        ],
        hints=[
            "NodePort must be in the 30000-32767 range by default.",
            "Imperative `create service nodeport` won't set the right selector - edit it to `app=web`.",
            "Easiest is to apply the declarative Service in solution.yaml.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Service (Advanced): Multi-port with named targetPort",
        namespace="lab-svc-advanced",
        est_minutes=9,
        scenario=dd(
            f"""
            In namespace `lab-svc-advanced`, a Deployment `web` exposes two
            named container ports: `http` (80) and `metrics` (9090)
            (see `setup.sh`).

            Create a ClusterIP Service `web` with two ports:

            - `name: http`, `port: 80`, `targetPort: http`
            - `name: metrics`, `port: 9090`, `targetPort: metrics`
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: lab-svc-advanced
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
                    - name: http
                      containerPort: 80
                    - name: metrics
                      containerPort: 9090
            """
        ),
        requirements=[
            Req("Service `web` http port 80 -> targetPort http",
                dd(
                    """
                    field_eq service web '{.spec.ports[?(@.name=="http")].port}' '80' \\
                      && field_eq service web '{.spec.ports[?(@.name=="http")].targetPort}' 'http'
                    """
                )),
            Req("Service `web` metrics port 9090 -> targetPort metrics",
                dd(
                    """
                    field_eq service web '{.spec.ports[?(@.name=="metrics")].port}' '9090' \\
                      && field_eq service web '{.spec.ports[?(@.name=="metrics")].targetPort}' 'metrics'
                    """
                )),
            Req("Service `web` has at least one endpoint", "endpoints_present web"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web
              namespace: lab-svc-advanced
            spec:
              selector:
                app: web
              ports:
              - name: http
                port: 80
                targetPort: http
              - name: metrics
                port: 9090
                targetPort: metrics
            """
        ),
        hints=[
            "When a Service has >1 port, every port entry must have a `name`.",
            "`targetPort` can reference a container port by its name (e.g. `http`).",
            "`kubectl explain service.spec.ports`.",
        ],
    ),
]
