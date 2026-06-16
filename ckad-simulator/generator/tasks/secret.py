"""Secret task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_wrong_key(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    sec = f"{app}-db"

    # Secret has key DB_PASSWORD but the Pod references DATABASE_PASSWORD.
    setup = c.yaml_join(
        f"""
        apiVersion: v1
        kind: Secret
        metadata:
          name: {sec}
          namespace: {ctx.namespace}
        type: Opaque
        stringData:
          DB_PASSWORD: s3cr3t-pw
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
            command: ["sh", "-c", "test -n \\"$DB_PASSWORD\\" && sleep 3600"]
            env:
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: {sec}
                  key: DATABASE_PASSWORD
        """,
    )

    solution = c.yaml_join(
        f"""
        apiVersion: v1
        kind: Secret
        metadata:
          name: {sec}
          namespace: {ctx.namespace}
        type: Opaque
        stringData:
          DB_PASSWORD: s3cr3t-pw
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
            command: ["sh", "-c", "test -n \\"$DB_PASSWORD\\" && sleep 3600"]
            env:
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: {sec}
                  key: DB_PASSWORD
        """,
    )

    description = c.dedent(
        f"""
        Pod `{app}` in namespace `{ctx.namespace}` fails to start. It injects an
        env var from Secret `{sec}`, but references a key that does not exist in
        the Secret.

        - Inspect the Secret keys and the Pod's `secretKeyRef`.
        - Make the Pod reference the correct existing key so `DB_PASSWORD` is
          populated and the Pod runs.
        - Do **not** change the Secret's data; fix the reference.
        - You may delete and recreate the Pod.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Pod {app} secretKeyRef key is DB_PASSWORD",
            c.chk_field_eq(
                "pod",
                app,
                "{.spec.containers[0].env[0].valueFrom.secretKeyRef.key}",
                "DB_PASSWORD",
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"Pod {app} is Running and ready",
            c.chk_pods_ready(f"app={app}"),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.SECRET,
        mode=Mode.TROUBLESHOOT,
        title=f"Fix the Secret key reference for {app}",
        namespace=ctx.namespace,
        est_minutes=7,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="The Secret key is DB_PASSWORD; point secretKeyRef.key at it.",
        hints=[
            "kubectl -n NS get secret SEC -o jsonpath='{.data}'; echo",
            "kubectl -n NS describe pod APP",
        ],
    )


def create_secret_volume(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    sec = f"{app}-tls-meta"

    solution = c.yaml_join(
        f"""
        apiVersion: v1
        kind: Secret
        metadata:
          name: {sec}
          namespace: {ctx.namespace}
        type: Opaque
        stringData:
          api-token: abc123token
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
            command: ["sh", "-c", "cat /etc/secret/api-token; sleep 3600"]
            volumeMounts:
            - name: secret-vol
              mountPath: /etc/secret
              readOnly: true
          volumes:
          - name: secret-vol
            secret:
              secretName: {sec}
        """,
    )

    description = c.dedent(
        f"""
        In namespace `{ctx.namespace}`:

        1. Create an Opaque Secret `{sec}` containing key `api-token` with value
           `abc123token`.
        2. Create a Pod `{app}` (image `{c.BUSYBOX}`, container `app`) that
           mounts the Secret as a volume at `/etc/secret` (read-only). Use
           command `["sh", "-c", "cat /etc/secret/api-token; sleep 3600"]`.

        The Pod must be `Running`.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Secret {sec} contains key api-token",
            c.dedent(
                f"""
                field_nonempty secret {sec} '{{.data.api-token}}'
                """
            ),
            weight=1.0,
        ),
        make_requirement(
            "R2",
            f"Pod {app} mounts the secret volume at /etc/secret",
            c.chk_field_eq(
                "pod",
                app,
                '{.spec.containers[0].volumeMounts[?(@.name=="secret-vol")].mountPath}',
                "/etc/secret",
            ),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"Pod {app} volume sources Secret {sec}",
            c.chk_field_eq(
                "pod",
                app,
                '{.spec.volumes[?(@.name=="secret-vol")].secret.secretName}',
                sec,
            ),
            weight=1.0,
        ),
        make_requirement(
            "R4",
            f"Pod {app} is Running and ready",
            c.chk_pods_ready(f"app={app}"),
            weight=1.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.SECRET,
        mode=Mode.CREATE,
        title=f"Mount a Secret as a volume in {app}",
        namespace=ctx.namespace,
        est_minutes=9,
        description_md=description,
        requirements=reqs,
        solution_yaml=solution,
        hints=[
            "kubectl -n NS create secret generic SEC --from-literal=api-token=abc123token",
            "kubectl explain pod.spec.volumes.secret",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="secret.troubleshoot.wrong_key",
        topic=Topic.SECRET,
        mode=Mode.TROUBLESHOOT,
        est_minutes=7,
        builder=troubleshoot_wrong_key,
        weight=1.5,
    ),
    TemplateSpec(
        key="secret.create.volume",
        topic=Topic.SECRET,
        mode=Mode.CREATE,
        est_minutes=9,
        builder=create_secret_volume,
        weight=1.7,
    ),
]
