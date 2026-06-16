"""Progressive labs: Ingress."""

from __future__ import annotations

from .common import NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Ingress"
TDIR = "06-ingress"

_NOTE = "Requires an Ingress controller in the cluster (e.g. ingress-nginx)."


def _svc(ns: str, name: str) -> str:
    return yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {name}
          namespace: {ns}
        spec:
          replicas: 1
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
        """,
        f"""
        apiVersion: v1
        kind: Service
        metadata:
          name: {name}
          namespace: {ns}
        spec:
          selector:
            app: {name}
          ports:
          - port: 80
            targetPort: 80
        """,
    )


LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Ingress (Beginner): Single host rule",
        namespace="lab-ing-beginner",
        est_minutes=7,
        scenario=dd(
            f"""
            {_NOTE}

            A Service `web` (port 80) runs in namespace `lab-ing-beginner`.
            Create an Ingress `web` that routes host `web.local`, path `/`
            (`pathType: Prefix`) to Service `web` on port `80`.
            """
        ),
        setup_yaml=_svc("lab-ing-beginner", "web"),
        requirements=[
            Req("Ingress `web` host is web.local",
                "field_eq ingress web '{.spec.rules[0].host}' 'web.local'"),
            Req("Ingress `web` path / Prefix -> web:80",
                dd(
                    """
                    field_eq ingress web '{.spec.rules[0].http.paths[0].path}' '/' \\
                      && field_eq ingress web '{.spec.rules[0].http.paths[0].pathType}' 'Prefix' \\
                      && field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.name}' 'web'
                    """
                )),
            Req("Ingress backend port is 80",
                "field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: networking.k8s.io/v1
            kind: Ingress
            metadata:
              name: web
              namespace: lab-ing-beginner
            spec:
              rules:
              - host: web.local
                http:
                  paths:
                  - path: /
                    pathType: Prefix
                    backend:
                      service:
                        name: web
                        port:
                          number: 80
            """
        ),
        imperative=[
            "kubectl -n lab-ing-beginner create ingress web --rule='web.local/*=web:80'",
        ],
        hints=[
            "`kubectl create ingress web --rule='web.local/*=web:80'` scaffolds it.",
            "`pathType: Prefix` with path `/` matches everything under the host.",
            "`kubectl explain ingress.spec.rules.http.paths`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Ingress (Intermediate): Path-based fanout",
        namespace="lab-ing-intermediate",
        est_minutes=9,
        scenario=dd(
            f"""
            {_NOTE}

            Two Services `app1` and `app2` (both port 80) run in namespace
            `lab-ing-intermediate`. Create an Ingress `fanout` on host
            `shop.local` that routes:

            - `/app1` (Prefix) -> Service `app1:80`
            - `/app2` (Prefix) -> Service `app2:80`
            """
        ),
        setup_yaml=yaml_join(
            _svc("lab-ing-intermediate", "app1"),
            _svc("lab-ing-intermediate", "app2"),
        ),
        requirements=[
            Req("Ingress `fanout` /app1 -> app1:80",
                dd(
                    """
                    field_eq ingress fanout '{.spec.rules[0].http.paths[?(@.path=="/app1")].backend.service.name}' 'app1' \\
                      && field_eq ingress fanout '{.spec.rules[0].http.paths[?(@.path=="/app1")].backend.service.port.number}' '80'
                    """
                )),
            Req("Ingress `fanout` /app2 -> app2:80",
                dd(
                    """
                    field_eq ingress fanout '{.spec.rules[0].http.paths[?(@.path=="/app2")].backend.service.name}' 'app2' \\
                      && field_eq ingress fanout '{.spec.rules[0].http.paths[?(@.path=="/app2")].backend.service.port.number}' '80'
                    """
                )),
            Req("Ingress host is shop.local",
                "field_eq ingress fanout '{.spec.rules[0].host}' 'shop.local'"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: networking.k8s.io/v1
            kind: Ingress
            metadata:
              name: fanout
              namespace: lab-ing-intermediate
            spec:
              rules:
              - host: shop.local
                http:
                  paths:
                  - path: /app1
                    pathType: Prefix
                    backend:
                      service:
                        name: app1
                        port:
                          number: 80
                  - path: /app2
                    pathType: Prefix
                    backend:
                      service:
                        name: app2
                        port:
                          number: 80
            """
        ),
        imperative=[
            "kubectl -n lab-ing-intermediate create ingress fanout --rule='shop.local/app1*=app1:80' --rule='shop.local/app2*=app2:80'",
        ],
        hints=[
            "Multiple `--rule` flags on the same host create multiple paths.",
            "Each path needs its own `backend.service`.",
            "Confirm with `kubectl -n lab-ing-intermediate describe ingress fanout`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Ingress (Advanced): Exact path + default backend",
        namespace="lab-ing-advanced",
        est_minutes=10,
        scenario=dd(
            f"""
            {_NOTE}

            A Service `web` (port 80) runs in namespace `lab-ing-advanced`.
            Create an Ingress `web` with:

            - an `ingressClassName: nginx`
            - host `api.local`, path `/healthz` with `pathType: Exact` ->
              Service `web:80`
            """
        ),
        setup_yaml=_svc("lab-ing-advanced", "web"),
        requirements=[
            Req("Ingress `web` ingressClassName is nginx",
                "field_eq ingress web '{.spec.ingressClassName}' 'nginx'"),
            Req("Path /healthz uses pathType Exact",
                dd(
                    """
                    field_eq ingress web '{.spec.rules[0].http.paths[0].path}' '/healthz' \\
                      && field_eq ingress web '{.spec.rules[0].http.paths[0].pathType}' 'Exact'
                    """
                )),
            Req("Backend is web:80",
                dd(
                    """
                    field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.name}' 'web' \\
                      && field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'
                    """
                )),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: networking.k8s.io/v1
            kind: Ingress
            metadata:
              name: web
              namespace: lab-ing-advanced
            spec:
              ingressClassName: nginx
              rules:
              - host: api.local
                http:
                  paths:
                  - path: /healthz
                    pathType: Exact
                    backend:
                      service:
                        name: web
                        port:
                          number: 80
            """
        ),
        hints=[
            "`pathType: Exact` matches only the exact path, no subpaths.",
            "`spec.ingressClassName` selects which controller handles the Ingress.",
            "`kubectl create ingress web --class=nginx --rule='api.local/healthz=web:80'` then set pathType Exact.",
        ],
    ),
]
