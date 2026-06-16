"""ConfigMap task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_missing_key(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    cm = f"{app}-config"

    setup = c.yaml_join(
        f"""
        apiVersion: v1
        kind: ConfigMap
        metadata:
          name: {cm}
          namespace: {ctx.namespace}
        data:
          LOG_LEVEL: info
        """,
        f"""
        apiVersion: v1
        kind: Pod
        metadata:
          name: {app}
          namespace: {ctx.namespace}
          labels:
            app: {app}
        spec:
          containers:
          - name: app
            image: {c.BUSYBOX}
            command: ["sh", "-c", "echo mode=$APP_MODE; sleep 3600"]
            env:
            - name: APP_MODE
              valueFrom:
                configMapKeyRef:
                  name: {cm}
                  key: APP_MODE
        """,
    )

    solution = c.yaml_join(
        f"""
        apiVersion: v1
        kind: ConfigMap
        metadata:
          name: {cm}
          namespace: {ctx.namespace}
        data:
          LOG_LEVEL: info
          APP_MODE: production
        """,
        f"""
        apiVersion: v1
        kind: Pod
        metadata:
          name: {app}
          namespace: {ctx.namespace}
          labels:
            app: {app}
        spec:
          containers:
          - name: app
            image: {c.BUSYBOX}
            command: ["sh", "-c", "echo mode=$APP_MODE; sleep 3600"]
            env:
            - name: APP_MODE
              valueFrom:
                configMapKeyRef:
                  name: {cm}
                  key: APP_MODE
        """,
    )

    description = c.dedent(
        f"""
        Pod `{app}` in namespace `{ctx.namespace}` will not start: it references
        key `APP_MODE` from ConfigMap `{cm}`, but that key does not exist
        (`CreateContainerConfigError`).

        - Add the key `APP_MODE` with value `production` to ConfigMap `{cm}`.
        - The existing key `LOG_LEVEL` must be preserved.
        - The Pod must reach `Running` and stay ready.
        - You may delete and recreate the Pod after fixing the ConfigMap.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"ConfigMap {cm} has APP_MODE=production",
            c.chk_field_eq("configmap", cm, "{.data.APP_MODE}", "production"),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"ConfigMap {cm} still has LOG_LEVEL=info",
            c.chk_field_eq("configmap", cm, "{.data.LOG_LEVEL}", "info"),
            weight=1.0,
        ),
        make_requirement(
            "R3",
            f"Pod {app} is Running and ready",
            c.chk_pods_ready(f"app={app}"),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.CONFIGMAP,
        mode=Mode.TROUBLESHOOT,
        title=f"Fix the missing ConfigMap key for {app}",
        namespace=ctx.namespace,
        est_minutes=7,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Add the APP_MODE key; recreate the Pod to clear the config error.",
        hints=[
            "kubectl -n NS describe pod APP  # CreateContainerConfigError",
            "kubectl -n NS edit configmap CM",
        ],
    )


def create_configmap_env(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    cm = f"{app}-settings"

    solution = c.yaml_join(
        f"""
        apiVersion: v1
        kind: ConfigMap
        metadata:
          name: {cm}
          namespace: {ctx.namespace}
        data:
          GREETING: hello
          TIER: backend
        """,
        f"""
        apiVersion: v1
        kind: Pod
        metadata:
          name: {app}
          namespace: {ctx.namespace}
          labels:
            app: {app}
        spec:
          containers:
          - name: app
            image: {c.BUSYBOX}
            command: ["sh", "-c", "echo $GREETING $TIER; sleep 3600"]
            envFrom:
            - configMapRef:
                name: {cm}
        """,
    )

    description = c.dedent(
        f"""
        In namespace `{ctx.namespace}`:

        1. Create a ConfigMap `{cm}` with these key/values:
           - `GREETING=hello`
           - `TIER=backend`
        2. Create a Pod `{app}` (image `{c.BUSYBOX}`, container name `app`) that
           loads **all** keys from `{cm}` as environment variables using
           `envFrom`. Use command
           `["sh", "-c", "echo $GREETING $TIER; sleep 3600"]`.

        The Pod must be `Running`.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"ConfigMap {cm} has GREETING=hello and TIER=backend",
            c.dedent(
                f"""
                field_eq configmap {cm} '{{.data.GREETING}}' 'hello' \\
                  && field_eq configmap {cm} '{{.data.TIER}}' 'backend'
                """
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"Pod {app} uses envFrom configMapRef {cm}",
            c.chk_field_eq(
                "pod",
                app,
                "{.spec.containers[0].envFrom[0].configMapRef.name}",
                cm,
            ),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"Pod {app} is Running and ready",
            c.chk_pods_ready(f"app={app}"),
            weight=1.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.CONFIGMAP,
        mode=Mode.CREATE,
        title=f"Create ConfigMap and wire it into {app}",
        namespace=ctx.namespace,
        est_minutes=8,
        description_md=description,
        requirements=reqs,
        solution_yaml=solution,
        hints=[
            "kubectl -n NS create configmap CM --from-literal=GREETING=hello --from-literal=TIER=backend",
            "kubectl explain pod.spec.containers.envFrom",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="configmap.troubleshoot.missing_key",
        topic=Topic.CONFIGMAP,
        mode=Mode.TROUBLESHOOT,
        est_minutes=7,
        builder=troubleshoot_missing_key,
        weight=1.5,
    ),
    TemplateSpec(
        key="configmap.create.envfrom",
        topic=Topic.CONFIGMAP,
        mode=Mode.CREATE,
        est_minutes=8,
        builder=create_configmap_env,
        weight=1.6,
    ),
]
