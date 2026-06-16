"""PersistentVolumeClaim task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_wrong_claim(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    pvc = f"{app}-data"

    # Pod references a claimName that does not exist -> Pod stuck Pending.
    setup = c.yaml_join(
        f"""
        apiVersion: v1
        kind: PersistentVolumeClaim
        metadata:
          name: {pvc}
          namespace: {ctx.namespace}
        spec:
          accessModes:
          - ReadWriteOnce
          resources:
            requests:
              storage: 128Mi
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
            command: ["sh", "-c", "echo data > /data/out.txt; sleep 3600"]
            volumeMounts:
            - name: data
              mountPath: /data
          volumes:
          - name: data
            persistentVolumeClaim:
              claimName: {app}-storage
        """,
    )

    solution = c.yaml_join(
        f"""
        apiVersion: v1
        kind: PersistentVolumeClaim
        metadata:
          name: {pvc}
          namespace: {ctx.namespace}
        spec:
          accessModes:
          - ReadWriteOnce
          resources:
            requests:
              storage: 128Mi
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
            command: ["sh", "-c", "echo data > /data/out.txt; sleep 3600"]
            volumeMounts:
            - name: data
              mountPath: /data
          volumes:
          - name: data
            persistentVolumeClaim:
              claimName: {pvc}
        """,
    )

    description = c.dedent(
        f"""
        Pod `{app}` in namespace `{ctx.namespace}` is stuck `Pending`: it mounts
        a PersistentVolumeClaim by a name that does not exist. The real claim is
        `{pvc}`.

        - Fix the Pod's `persistentVolumeClaim.claimName` to reference `{pvc}`.
        - Recreate the Pod (the volume reference is immutable).
        - The PVC must be `Bound` and the Pod must be `Running`.

        > Requires a default StorageClass in the cluster (Docker Desktop / kind
        > / minikube all provide one).
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Pod {app} references PVC {pvc}",
            c.chk_field_eq(
                "pod",
                app,
                '{.spec.volumes[?(@.name=="data")].persistentVolumeClaim.claimName}',
                pvc,
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"PVC {pvc} is Bound",
            c.chk_field_eq("pvc", pvc, "{.status.phase}", "Bound"),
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
        topic=Topic.PVC,
        mode=Mode.TROUBLESHOOT,
        title=f"Fix the PVC reference for {app}",
        namespace=ctx.namespace,
        est_minutes=8,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Point claimName at the existing PVC and recreate the Pod.",
        hints=[
            "kubectl -n NS describe pod APP  # persistentvolumeclaim not found",
            "kubectl -n NS get pvc",
        ],
    )


def create_pvc(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    pvc = f"{app}-pvc"

    solution = c.yaml_join(
        f"""
        apiVersion: v1
        kind: PersistentVolumeClaim
        metadata:
          name: {pvc}
          namespace: {ctx.namespace}
        spec:
          accessModes:
          - ReadWriteOnce
          resources:
            requests:
              storage: 256Mi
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
            command: ["sh", "-c", "echo persisted > /srv/data.txt; sleep 3600"]
            volumeMounts:
            - name: store
              mountPath: /srv
          volumes:
          - name: store
            persistentVolumeClaim:
              claimName: {pvc}
        """,
    )

    description = c.dedent(
        f"""
        In namespace `{ctx.namespace}`:

        1. Create a PersistentVolumeClaim `{pvc}` requesting `256Mi` with access
           mode `ReadWriteOnce` (use the default StorageClass).
        2. Create a Pod `{app}` (image `{c.BUSYBOX}`, container `app`) that
           mounts `{pvc}` at `/srv` and writes a file there. Use command
           `["sh", "-c", "echo persisted > /srv/data.txt; sleep 3600"]`.

        The PVC must be `Bound` and the Pod `Running`.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"PVC {pvc} requests 256Mi ReadWriteOnce",
            c.dedent(
                f"""
                field_eq pvc {pvc} '{{.spec.resources.requests.storage}}' '256Mi' \\
                  && field_contains pvc {pvc} '{{.spec.accessModes[0]}}' 'ReadWriteOnce'
                """
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"PVC {pvc} is Bound",
            c.chk_field_eq("pvc", pvc, "{.status.phase}", "Bound"),
            weight=1.0,
        ),
        make_requirement(
            "R3",
            f"Pod {app} mounts {pvc} at /srv and is Running",
            c.dedent(
                f"""
                field_eq pod {app} '{{.spec.volumes[?(@.name=="store")].persistentVolumeClaim.claimName}}' '{pvc}' \\
                  && pods_ready_by_label 'app={app}'
                """
            ),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.PVC,
        mode=Mode.CREATE,
        title=f"Create a PVC and mount it in {app}",
        namespace=ctx.namespace,
        est_minutes=9,
        description_md=description,
        requirements=reqs,
        solution_yaml=solution,
        hints=[
            "kubectl explain pvc.spec",
            "kubectl -n NS get pvc  # phase should become Bound",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="pvc.troubleshoot.wrong_claim",
        topic=Topic.PVC,
        mode=Mode.TROUBLESHOOT,
        est_minutes=8,
        builder=troubleshoot_wrong_claim,
        weight=1.7,
    ),
    TemplateSpec(
        key="pvc.create.basic",
        topic=Topic.PVC,
        mode=Mode.CREATE,
        est_minutes=9,
        builder=create_pvc,
        weight=1.7,
    ),
]
