"""Deployment task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_bad_image(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    good_image = c.pick_web_image(ctx.rng)
    bad_image = good_image.rsplit(":", 1)[0] + ":1.99.9-nope"

    setup = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
          labels:
            app: {app}
        spec:
          replicas: 3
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
                image: {bad_image}
                ports:
                - containerPort: 80
        """
    )

    solution = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
          labels:
            app: {app}
        spec:
          replicas: 3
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
                image: {good_image}
                ports:
                - containerPort: 80
        """
    )

    description = c.dedent(
        f"""
        The Deployment `{app}` in namespace `{ctx.namespace}` was rolled out
        with a bad image reference and is stuck: no Pods become ready.

        - Investigate the rollout (`kubectl rollout status`, `describe`, events).
        - Correct the container image so the Deployment becomes fully available
          with **3** ready replicas.
        - Do **not** change the replica count, labels, or the container name.

        The image should be a valid, pullable tag of the same image family
        (`{good_image}`).
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Deployment {app} has 3 ready replicas",
            c.chk_deploy_available(app),
            weight=2.0,
        ),
        make_requirement(
            "R2",
            f"Deployment {app} uses image {good_image}",
            c.chk_field_eq(
                "deployment",
                app,
                "{.spec.template.spec.containers[0].image}",
                good_image,
            ),
            weight=1.5,
        ),
        make_requirement(
            "R3",
            f"Deployment {app} still declares replicas: 3",
            c.chk_field_eq("deployment", app, "{.spec.replicas}", "3"),
            weight=1.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.DEPLOYMENT,
        mode=Mode.TROUBLESHOOT,
        title=f"Repair the stuck {app} Deployment",
        namespace=ctx.namespace,
        est_minutes=8,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes=f"Edit the image from a non-existent tag back to `{good_image}`.",
        hints=[
            "kubectl -n NS rollout status deploy/APP",
            "kubectl -n NS get pods  # look for ImagePullBackOff / ErrImagePull",
            "kubectl -n NS set image deploy/APP web=IMAGE",
        ],
    )


def troubleshoot_selector_mismatch(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)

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
                app: {app}-v2
            spec:
              containers:
              - name: web
                image: {image}
                ports:
                - containerPort: 80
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
    )

    description = c.dedent(
        f"""
        The Deployment `{app}` in namespace `{ctx.namespace}` was applied but
        the API server rejected it / it does not progress because the Pod
        template labels do not match the Deployment's `selector.matchLabels`.

        - Align the Pod template labels with the selector (`app: {app}`).
        - The Deployment must reach **2** ready replicas.
        - Keep the selector as `app: {app}`.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Pod template label app={app} matches the selector",
            c.chk_field_eq(
                "deployment",
                app,
                "{.spec.template.metadata.labels.app}",
                app,
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"Deployment {app} has 2 ready replicas",
            c.chk_deploy_available(app),
            weight=2.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.DEPLOYMENT,
        mode=Mode.TROUBLESHOOT,
        title=f"Fix the {app} Deployment selector mismatch",
        namespace=ctx.namespace,
        est_minutes=7,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Pod template labels must equal the selector matchLabels.",
        hints=[
            "kubectl -n NS get deploy APP -o yaml | less",
            "Compare spec.selector.matchLabels with spec.template.metadata.labels",
        ],
    )


def create_deployment(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    image = c.pick_web_image(ctx.rng)
    replicas = ctx.rng.choice([3, 4])

    solution = c.yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {app}
          namespace: {ctx.namespace}
          labels:
            app: {app}
        spec:
          replicas: {replicas}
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
                resources:
                  requests:
                    cpu: 50m
                    memory: 64Mi
                  limits:
                    cpu: 200m
                    memory: 128Mi
        """
    )

    description = c.dedent(
        f"""
        Create a Deployment named `{app}` in namespace `{ctx.namespace}`.

        - Image: `{image}`
        - Replicas: `{replicas}`
        - Container name: `web`, container port `80`
        - Pod label: `app: {app}`
        - Set resource requests `cpu=50m, memory=64Mi` and limits
          `cpu=200m, memory=128Mi` on the container.

        The Deployment must become fully available.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Deployment {app} exists with image {image}",
            c.chk_field_eq(
                "deployment",
                app,
                "{.spec.template.spec.containers[0].image}",
                image,
            ),
            weight=1.0,
        ),
        make_requirement(
            "R2",
            f"Deployment {app} declares replicas: {replicas}",
            c.chk_field_eq("deployment", app, "{.spec.replicas}", str(replicas)),
            weight=1.0,
        ),
        make_requirement(
            "R3",
            "Container requests cpu=50m and memory=64Mi",
            c.dedent(
                f"""
                field_eq deployment {app} '{{.spec.template.spec.containers[0].resources.requests.cpu}}' '50m' \\
                  && field_eq deployment {app} '{{.spec.template.spec.containers[0].resources.requests.memory}}' '64Mi'
                """
            ),
            weight=1.5,
        ),
        make_requirement(
            "R4",
            f"Deployment {app} is fully available",
            c.chk_deploy_available(app),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.DEPLOYMENT,
        mode=Mode.CREATE,
        title=f"Create the {app} Deployment",
        namespace=ctx.namespace,
        est_minutes=8,
        description_md=description,
        requirements=reqs,
        solution_yaml=solution,
        hints=[
            "kubectl -n NS create deploy APP --image=IMAGE --replicas=N --dry-run=client -o yaml",
            "kubectl explain deployment.spec.template.spec.containers.resources",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="deployment.troubleshoot.bad_image",
        topic=Topic.DEPLOYMENT,
        mode=Mode.TROUBLESHOOT,
        est_minutes=8,
        builder=troubleshoot_bad_image,
        weight=2.0,
    ),
    TemplateSpec(
        key="deployment.troubleshoot.selector_mismatch",
        topic=Topic.DEPLOYMENT,
        mode=Mode.TROUBLESHOOT,
        est_minutes=7,
        builder=troubleshoot_selector_mismatch,
        weight=1.6,
    ),
    TemplateSpec(
        key="deployment.create.basic",
        topic=Topic.DEPLOYMENT,
        mode=Mode.CREATE,
        est_minutes=8,
        builder=create_deployment,
        weight=1.8,
    ),
]
