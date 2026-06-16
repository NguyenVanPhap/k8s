"""Probe (liveness/readiness) task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_aggressive_liveness(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)

    # Liveness probe hits a non-existent path with no initial delay -> the
    # container is killed and restarts repeatedly (CrashLoop-ish).
    setup = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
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
                livenessProbe:
                  httpGet:
                    path: /healthz-does-not-exist
                    port: 80
                  initialDelaySeconds: 0
                  periodSeconds: 2
                  failureThreshold: 1
        """
    )

    solution = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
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
                livenessProbe:
                  httpGet:
                    path: /
                    port: 80
                  initialDelaySeconds: 5
                  periodSeconds: 10
                  failureThreshold: 3
        """
    )

    description = c.dedent(
        f"""
        The Deployment `{app}` in namespace `{ctx.namespace}` keeps restarting:
        the liveness probe targets a path that returns 404 and is far too
        aggressive (no initial delay, 2s period, failureThreshold 1).

        - Fix the liveness probe so the container stays alive. The web server
          serves `/` on port `80`.
        - Use a sane `initialDelaySeconds` (>=5) and `periodSeconds` (>=10).
        - The Pod must run with **0 restarts** sustained.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            "Liveness probe path is / (a path the server serves)",
            c.chk_field_eq(
                "deployment",
                app,
                "{.spec.template.spec.containers[0].livenessProbe.httpGet.path}",
                "/",
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"Deployment {app} is available",
            c.chk_deploy_available(app),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"{app} Pods have 0 restarts",
            c.dedent(
                f"""
                restarts_zero 'app={app}'
                """
            ),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.PROBES,
        mode=Mode.TROUBLESHOOT,
        title=f"Tame the liveness probe for {app}",
        namespace=ctx.namespace,
        est_minutes=9,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Point liveness at / and relax delays/thresholds.",
        hints=[
            "kubectl -n NS describe pod -l app=APP  # Liveness probe failed: HTTP 404",
            "kubectl explain deployment.spec.template.spec.containers.livenessProbe",
        ],
    )


def create_probes(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)

    solution = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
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
                readinessProbe:
                  httpGet:
                    path: /
                    port: 80
                  initialDelaySeconds: 3
                  periodSeconds: 5
                livenessProbe:
                  tcpSocket:
                    port: 80
                  initialDelaySeconds: 10
                  periodSeconds: 15
        """
    )

    description = c.dedent(
        f"""
        Create a Deployment `{app}` (image `{image}`, container `web`, port
        `80`, 1 replica, label `app: {app}`) in namespace `{ctx.namespace}` with:

        - A **readiness** probe: HTTP GET `/` on port `80`,
          `initialDelaySeconds: 3`, `periodSeconds: 5`.
        - A **liveness** probe: TCP socket on port `80`,
          `initialDelaySeconds: 10`, `periodSeconds: 15`.

        The Deployment must become available.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            "Readiness probe is HTTP GET / on port 80",
            c.dedent(
                f"""
                field_eq deployment {app} '{{.spec.template.spec.containers[0].readinessProbe.httpGet.path}}' '/' \\
                  && field_eq deployment {app} '{{.spec.template.spec.containers[0].readinessProbe.httpGet.port}}' '80'
                """
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            "Liveness probe is a TCP socket on port 80",
            c.chk_field_eq(
                "deployment",
                app,
                "{.spec.template.spec.containers[0].livenessProbe.tcpSocket.port}",
                "80",
            ),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"Deployment {app} is available",
            c.chk_deploy_available(app),
            weight=1.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.PROBES,
        mode=Mode.CREATE,
        title=f"Add readiness and liveness probes to {app}",
        namespace=ctx.namespace,
        est_minutes=9,
        description_md=description,
        requirements=reqs,
        solution_yaml=solution,
        hints=[
            "kubectl explain deployment.spec.template.spec.containers.readinessProbe",
            "Build the Deployment with --dry-run=client -o yaml then add probes",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="probes.troubleshoot.aggressive_liveness",
        topic=Topic.PROBES,
        mode=Mode.TROUBLESHOOT,
        est_minutes=9,
        builder=troubleshoot_aggressive_liveness,
        weight=1.8,
    ),
    TemplateSpec(
        key="probes.create.readiness_liveness",
        topic=Topic.PROBES,
        mode=Mode.CREATE,
        est_minutes=9,
        builder=create_probes,
        weight=1.7,
    ),
]
