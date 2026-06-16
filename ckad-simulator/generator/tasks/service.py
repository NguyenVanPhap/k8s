"""Service task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_selector(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)
    svc = f"{app}-svc"

    # Service selector points at a label the Pods don't have, and targetPort
    # is wrong -> 0 endpoints.
    setup = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
        spec:
          replicas: 2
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
          namespace: {ctx.namespace}
        spec:
          selector:
            app: {app}-old
          ports:
          - port: 80
            targetPort: 8080
        """,
    )

    solution = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
        spec:
          replicas: 2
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
          namespace: {ctx.namespace}
        spec:
          selector:
            app: {app}
          ports:
          - port: 80
            targetPort: 80
        """,
    )

    description = c.dedent(
        f"""
        Service `{svc}` in namespace `{ctx.namespace}` has **no endpoints**, so
        traffic never reaches the `{app}` Pods.

        - Find why the Service selects no Pods and why the target port is wrong.
        - Fix the Service so it selects the `{app}` Pods (`app: {app}`) and
          forwards `port: 80` to the container's `targetPort: 80`.
        - The Service must list at least one ready endpoint.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Service {svc} selector is app={app}",
            c.chk_field_eq("service", svc, "{.spec.selector.app}", app),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"Service {svc} targetPort is 80",
            c.chk_field_eq("service", svc, "{.spec.ports[0].targetPort}", "80"),
            weight=1.0,
        ),
        make_requirement(
            "R3",
            f"Service {svc} has at least one endpoint",
            c.dedent(
                f"""
                endpoints_present {svc}
                """
            ),
            weight=2.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.SERVICE,
        mode=Mode.TROUBLESHOOT,
        title=f"Restore endpoints for Service {svc}",
        namespace=ctx.namespace,
        est_minutes=8,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Fix the selector to app=APP and targetPort to 80.",
        hints=[
            "kubectl -n NS get endpoints SVC",
            "kubectl -n NS describe svc SVC  # compare selector to pod labels",
        ],
    )


def create_expose(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)
    svc = f"{app}-svc"

    solution = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
        spec:
          replicas: 2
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
          namespace: {ctx.namespace}
        spec:
          type: ClusterIP
          selector:
            app: {app}
          ports:
          - port: 8080
            targetPort: 80
        """,
    )

    description = c.dedent(
        f"""
        A Deployment `{app}` (image `{image}`, label `app: {app}`, 2 replicas,
        container port `80`) already runs in namespace `{ctx.namespace}`.

        Create a `ClusterIP` Service `{svc}` that:

        - Selects the `{app}` Pods.
        - Listens on `port: 8080` and forwards to container `targetPort: 80`.

        The Service must have at least one ready endpoint.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Service {svc} is type ClusterIP",
            c.chk_field_eq("service", svc, "{.spec.type}", "ClusterIP"),
            weight=1.0,
        ),
        make_requirement(
            "R2",
            f"Service {svc} listens on port 8080 -> targetPort 80",
            c.dedent(
                f"""
                field_eq service {svc} '{{.spec.ports[0].port}}' '8080' \\
                  && field_eq service {svc} '{{.spec.ports[0].targetPort}}' '80'
                """
            ),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"Service {svc} has at least one endpoint",
            c.dedent(
                f"""
                endpoints_present {svc}
                """
            ),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.SERVICE,
        mode=Mode.CREATE,
        title=f"Expose {app} with a ClusterIP Service",
        namespace=ctx.namespace,
        est_minutes=6,
        description_md=description,
        requirements=reqs,
        setup_yaml=c.yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: {app}
              namespace: {ctx.namespace}
            spec:
              replicas: 2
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
            """
        ),
        solution_yaml=solution,
        hints=[
            "kubectl -n NS expose deploy APP --name=SVC --port=8080 --target-port=80",
            "kubectl -n NS get endpoints SVC",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="service.troubleshoot.selector",
        topic=Topic.SERVICE,
        mode=Mode.TROUBLESHOOT,
        est_minutes=8,
        builder=troubleshoot_selector,
        weight=1.8,
    ),
    TemplateSpec(
        key="service.create.expose",
        topic=Topic.SERVICE,
        mode=Mode.CREATE,
        est_minutes=6,
        builder=create_expose,
        weight=1.5,
    ),
]
