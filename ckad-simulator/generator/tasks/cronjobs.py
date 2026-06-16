"""CronJob task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_schedule_suspended(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    cj = f"{app}-report"

    # Invalid schedule field and suspend: true -> never fires.
    setup = c.yaml_join(
        f"""
        apiVersion: batch/v1
        kind: CronJob
        metadata:
          name: {cj}
          namespace: {ctx.namespace}
        spec:
          schedule: "*/5 * * *"
          suspend: true
          jobTemplate:
            spec:
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: report
                    image: {c.BUSYBOX}
                    command: ["sh", "-c", "echo report generated"]
        """
    )

    solution = c.yaml_join(
        f"""
        apiVersion: batch/v1
        kind: CronJob
        metadata:
          name: {cj}
          namespace: {ctx.namespace}
        spec:
          schedule: "*/5 * * * *"
          suspend: false
          jobTemplate:
            spec:
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: report
                    image: {c.BUSYBOX}
                    command: ["sh", "-c", "echo report generated"]
        """
    )

    description = c.dedent(
        f"""
        CronJob `{cj}` in namespace `{ctx.namespace}` never fires. It has an
        invalid 5-field schedule and is suspended.

        - The intended schedule is every 5 minutes: `*/5 * * * *`.
        - The CronJob must not be suspended (`suspend: false`).
        - Keep the job template's container and command as-is.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"CronJob {cj} schedule is '*/5 * * * *'",
            c.chk_field_eq("cronjob", cj, "{.spec.schedule}", "*/5 * * * *"),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"CronJob {cj} is not suspended",
            c.chk_field_eq("cronjob", cj, "{.spec.suspend}", "false"),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.CRONJOBS,
        mode=Mode.TROUBLESHOOT,
        title=f"Repair the {cj} CronJob schedule",
        namespace=ctx.namespace,
        est_minutes=6,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Correct the cron expression to 5 fields and unsuspend.",
        hints=[
            "kubectl -n NS get cronjob CJ -o yaml",
            "A valid cron schedule has 5 space-separated fields",
        ],
    )


def create_cronjob(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    cj = f"{app}-cleanup"

    solution = c.yaml_join(
        f"""
        apiVersion: batch/v1
        kind: CronJob
        metadata:
          name: {cj}
          namespace: {ctx.namespace}
        spec:
          schedule: "0 2 * * *"
          jobTemplate:
            spec:
              template:
                spec:
                  restartPolicy: OnFailure
                  containers:
                  - name: cleanup
                    image: {c.BUSYBOX}
                    command: ["sh", "-c", "echo cleaning up old data"]
        """
    )

    description = c.dedent(
        f"""
        In namespace `{ctx.namespace}`, create a CronJob `{cj}` that:

        - Runs daily at 02:00 (`schedule: "0 2 * * *"`).
        - Uses image `{c.BUSYBOX}`, container `cleanup`, command
          `["sh", "-c", "echo cleaning up old data"]`.
        - Job pods use `restartPolicy: OnFailure`.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"CronJob {cj} schedule is '0 2 * * *'",
            c.chk_field_eq("cronjob", cj, "{.spec.schedule}", "0 2 * * *"),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            "Job template restartPolicy is OnFailure",
            c.chk_field_eq(
                "cronjob",
                cj,
                "{.spec.jobTemplate.spec.template.spec.restartPolicy}",
                "OnFailure",
            ),
            weight=1.0,
        ),
        make_requirement(
            "R3",
            f"CronJob {cj} container image is {c.BUSYBOX}",
            c.chk_field_eq(
                "cronjob",
                cj,
                "{.spec.jobTemplate.spec.template.spec.containers[0].image}",
                c.BUSYBOX,
            ),
            weight=1.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.CRONJOBS,
        mode=Mode.CREATE,
        title=f"Create the {cj} CronJob",
        namespace=ctx.namespace,
        est_minutes=6,
        description_md=description,
        requirements=reqs,
        solution_yaml=solution,
        hints=[
            'kubectl -n NS create cronjob CJ --image=busybox:1.36 --schedule="0 2 * * *" -- sh -c "echo cleaning up old data"',
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="cronjobs.troubleshoot.schedule",
        topic=Topic.CRONJOBS,
        mode=Mode.TROUBLESHOOT,
        est_minutes=6,
        builder=troubleshoot_schedule_suspended,
        weight=1.4,
    ),
    TemplateSpec(
        key="cronjobs.create.basic",
        topic=Topic.CRONJOBS,
        mode=Mode.CREATE,
        est_minutes=6,
        builder=create_cronjob,
        weight=1.4,
    ),
]
