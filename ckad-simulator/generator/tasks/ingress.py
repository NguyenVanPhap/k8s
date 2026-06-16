"""Ingress task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def _backing_workload(app: str, image: str, ns: str, svc: str, svc_port: int) -> str:
    return c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ns}
        spec:
          replicas: 1
          selector:
            matchLabels:
              app: {app}
          template:
            metadata:
              labels:
                app: {app}
            spec:
              containers:
              - name: web
                image: {image}
                ports:
                - containerPort: 80
        """,
        f"""
        apiVersion: v1
        kind: Service
        metadata:
          name: {svc}
          namespace: {ns}
        spec:
          selector:
            app: {app}
          ports:
          - port: {svc_port}
            targetPort: 80
        """,
    )


def troubleshoot_wrong_backend(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)
    svc = f"{app}-svc"
    host = f"{app}.local"

    workload = _backing_workload(app, image, ctx.namespace, svc, 80)

    # Ingress points to a wrong service name and wrong port.
    setup = c.yaml_join(
        workload,
        f"""
        apiVersion: networking.k8s.io/v1
        kind: Ingress
        metadata:
          name: {app}-ing
          namespace: {ctx.namespace}
        spec:
          rules:
          - host: {host}
            http:
              paths:
              - path: /
                pathType: Prefix
                backend:
                  service:
                    name: {app}-missing
                    port:
                      number: 9090
        """,
    )

    solution = c.yaml_join(
        workload,
        f"""
        apiVersion: networking.k8s.io/v1
        kind: Ingress
        metadata:
          name: {app}-ing
          namespace: {ctx.namespace}
        spec:
          rules:
          - host: {host}
            http:
              paths:
              - path: /
                pathType: Prefix
                backend:
                  service:
                    name: {svc}
                    port:
                      number: 80
        """,
    )

    description = c.dedent(
        f"""
        Ingress `{app}-ing` in namespace `{ctx.namespace}` routes host
        `{host}` but points at a backend Service that does not exist and on the
        wrong port.

        - The backing Service is `{svc}` listening on port `80`.
        - Fix the Ingress rule's backend `service.name` and `service.port.number`
          so `/` on host `{host}` reaches `{svc}:80`.
        - Keep `pathType: Prefix` and `path: /`.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Ingress backend service name is {svc}",
            c.chk_field_eq(
                "ingress",
                f"{app}-ing",
                "{.spec.rules[0].http.paths[0].backend.service.name}",
                svc,
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            "Ingress backend service port is 80",
            c.chk_field_eq(
                "ingress",
                f"{app}-ing",
                "{.spec.rules[0].http.paths[0].backend.service.port.number}",
                "80",
            ),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"Service {svc} exists with at least one endpoint",
            c.dedent(
                f"""
                endpoints_present {svc}
                """
            ),
            weight=1.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.INGRESS,
        mode=Mode.TROUBLESHOOT,
        title=f"Fix the {app} Ingress backend",
        namespace=ctx.namespace,
        est_minutes=8,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Point the backend at the real service name and port 80.",
        hints=[
            "kubectl -n NS describe ingress APP-ing",
            "kubectl -n NS get svc  # confirm the real backend name/port",
        ],
    )


def create_ingress(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)
    svc = f"{app}-svc"
    host = f"{app}.example.com"

    workload = _backing_workload(app, image, ctx.namespace, svc, 80)

    solution = c.yaml_join(
        workload,
        f"""
        apiVersion: networking.k8s.io/v1
        kind: Ingress
        metadata:
          name: {app}-ing
          namespace: {ctx.namespace}
        spec:
          rules:
          - host: {host}
            http:
              paths:
              - path: /app
                pathType: Prefix
                backend:
                  service:
                    name: {svc}
                    port:
                      number: 80
        """,
    )

    description = c.dedent(
        f"""
        A Deployment `{app}` and Service `{svc}` (port `80`) already run in
        namespace `{ctx.namespace}`.

        Create an Ingress `{app}-ing` that routes:

        - Host: `{host}`
        - Path: `/app` with `pathType: Prefix`
        - Backend: Service `{svc}` on port `80`
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Ingress {app}-ing host is {host}",
            c.chk_field_eq(
                "ingress", f"{app}-ing", "{.spec.rules[0].host}", host
            ),
            weight=1.0,
        ),
        make_requirement(
            "R2",
            "Ingress path is /app with pathType Prefix",
            c.dedent(
                f"""
                field_eq ingress {app}-ing '{{.spec.rules[0].http.paths[0].path}}' '/app' \\
                  && field_eq ingress {app}-ing '{{.spec.rules[0].http.paths[0].pathType}}' 'Prefix'
                """
            ),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"Ingress backend is {svc}:80",
            c.dedent(
                f"""
                field_eq ingress {app}-ing '{{.spec.rules[0].http.paths[0].backend.service.name}}' '{svc}' \\
                  && field_eq ingress {app}-ing '{{.spec.rules[0].http.paths[0].backend.service.port.number}}' '80'
                """
            ),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.INGRESS,
        mode=Mode.CREATE,
        title=f"Create an Ingress for {app}",
        namespace=ctx.namespace,
        est_minutes=8,
        description_md=description,
        requirements=reqs,
        setup_yaml=workload,
        solution_yaml=solution,
        hints=[
            "kubectl -n NS create ingress APP-ing --rule='HOST/app*=SVC:80' --dry-run=client -o yaml",
            "kubectl explain ingress.spec.rules.http.paths",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="ingress.troubleshoot.wrong_backend",
        topic=Topic.INGRESS,
        mode=Mode.TROUBLESHOOT,
        est_minutes=8,
        builder=troubleshoot_wrong_backend,
        weight=1.6,
    ),
    TemplateSpec(
        key="ingress.create.rule",
        topic=Topic.INGRESS,
        mode=Mode.CREATE,
        est_minutes=8,
        builder=create_ingress,
        weight=1.6,
    ),
]
