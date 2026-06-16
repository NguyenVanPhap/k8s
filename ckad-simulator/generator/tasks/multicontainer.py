"""Multi-container Pod task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_shared_volume(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)

    # Writer writes to /data, reader mounts the shared volume at /wrong so it
    # never sees the file. Also the shared emptyDir is only mounted on one
    # container. Fix: mount the same emptyDir on both at /data.
    setup = c.yaml_join(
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
          - name: writer
            image: {c.BUSYBOX}
            command: ["sh", "-c", "echo hello > /data/message.txt; sleep 3600"]
            volumeMounts:
            - name: shared
              mountPath: /data
          - name: reader
            image: {c.BUSYBOX}
            command: ["sh", "-c", "until cat /data/message.txt; do sleep 2; done; sleep 3600"]
            volumeMounts:
            - name: shared
              mountPath: /wrong
          volumes:
          - name: shared
            emptyDir: {{}}
        """
    )

    solution = c.yaml_join(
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
          - name: writer
            image: {c.BUSYBOX}
            command: ["sh", "-c", "echo hello > /data/message.txt; sleep 3600"]
            volumeMounts:
            - name: shared
              mountPath: /data
          - name: reader
            image: {c.BUSYBOX}
            command: ["sh", "-c", "until cat /data/message.txt; do sleep 2; done; sleep 3600"]
            volumeMounts:
            - name: shared
              mountPath: /data
          volumes:
          - name: shared
            emptyDir: {{}}
        """
    )

    description = c.dedent(
        f"""
        Pod `{app}` in namespace `{ctx.namespace}` has a `writer` and a `reader`
        container that share an `emptyDir`. The writer writes
        `/data/message.txt`, but the reader mounts the shared volume at the
        wrong path and can never read the file.

        - Mount the shared volume in the `reader` container at `/data` (matching
          the writer) so both containers share the same directory.
        - Recreate the Pod (Pods are immutable for this change).
        - Both containers must end up Ready.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            "reader container mounts the shared volume at /data",
            c.chk_field_eq(
                "pod",
                app,
                '{.spec.containers[?(@.name=="reader")].volumeMounts[?(@.name=="shared")].mountPath}',
                "/data",
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"Pod {app} has both containers ready (2/2)",
            c.dedent(
                f"""
                containers_ready {app} 2
                """
            ),
            weight=2.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.MULTICONTAINER,
        mode=Mode.TROUBLESHOOT,
        title=f"Fix the shared volume in Pod {app}",
        namespace=ctx.namespace,
        est_minutes=9,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Mount the emptyDir at /data in both containers.",
        hints=[
            "kubectl -n NS logs APP -c reader",
            "Both containers must mount the same volume at the same path",
        ],
    )


def create_sidecar(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)

    solution = c.yaml_join(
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
            image: {image}
            ports:
            - containerPort: 80
            volumeMounts:
            - name: logs
              mountPath: /var/log/app
          - name: log-shipper
            image: {c.BUSYBOX}
            command: ["sh", "-c", "tail -F /var/log/app/access.log 2>/dev/null || sleep 3600"]
            volumeMounts:
            - name: logs
              mountPath: /var/log/app
          volumes:
          - name: logs
            emptyDir: {{}}
        """
    )

    description = c.dedent(
        f"""
        In namespace `{ctx.namespace}`, create a multi-container Pod `{app}`
        (label `app: {app}`) with a logging sidecar:

        - Main container `app`: image `{image}`, port `80`, mounts an `emptyDir`
          volume `logs` at `/var/log/app`.
        - Sidecar container `log-shipper`: image `{c.BUSYBOX}`, command
          `["sh", "-c", "tail -F /var/log/app/access.log 2>/dev/null || sleep 3600"]`,
          mounts the **same** `logs` volume at `/var/log/app`.

        Both containers must be Ready (2/2).
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Pod {app} has containers named app and log-shipper",
            c.dedent(
                f"""
                field_contains pod {app} '{{.spec.containers[*].name}}' 'app' \\
                  && field_contains pod {app} '{{.spec.containers[*].name}}' 'log-shipper'
                """
            ),
            weight=1.0,
        ),
        make_requirement(
            "R2",
            "Both containers mount the shared logs volume at /var/log/app",
            c.dedent(
                f"""
                field_eq pod {app} '{{.spec.containers[?(@.name=="app")].volumeMounts[?(@.name=="logs")].mountPath}}' '/var/log/app' \\
                  && field_eq pod {app} '{{.spec.containers[?(@.name=="log-shipper")].volumeMounts[?(@.name=="logs")].mountPath}}' '/var/log/app'
                """
            ),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"Pod {app} is Ready (2/2)",
            c.dedent(
                f"""
                containers_ready {app} 2
                """
            ),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.MULTICONTAINER,
        mode=Mode.CREATE,
        title=f"Create a sidecar Pod {app}",
        namespace=ctx.namespace,
        est_minutes=10,
        description_md=description,
        requirements=reqs,
        solution_yaml=solution,
        hints=[
            "kubectl run APP --image=IMAGE --dry-run=client -o yaml > pod.yaml",
            "Add a second container and a shared emptyDir volume",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="multicontainer.troubleshoot.shared_volume",
        topic=Topic.MULTICONTAINER,
        mode=Mode.TROUBLESHOOT,
        est_minutes=9,
        builder=troubleshoot_shared_volume,
        weight=1.8,
    ),
    TemplateSpec(
        key="multicontainer.create.sidecar",
        topic=Topic.MULTICONTAINER,
        mode=Mode.CREATE,
        est_minutes=10,
        builder=create_sidecar,
        weight=1.9,
    ),
]
