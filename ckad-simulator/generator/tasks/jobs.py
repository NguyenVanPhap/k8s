"""Job task templates."""

from __future__ import annotations

from ..models import Mode, Task, TaskContext, TemplateSpec, Topic, make_requirement
from . import _common as c


def troubleshoot_failing_command(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    job = f"{app}-migrate"

    # restartPolicy missing -> defaults invalid for Job (must be Never/OnFailure)
    # and the command exits non-zero, so the Job never completes.
    setup = c.yaml_join(
        f"""
        apiVersion: batch/v1
        kind: Job
        metadata:
          name: {job}
          namespace: {ctx.namespace}
        spec:
          backoffLimit: 2
          template:
            metadata:
              labels:
                job: {job}
            spec:
              restartPolicy: Never
              containers:
              - name: migrate
                image: {c.BUSYBOX}
                command: ["sh", "-c", "exit 1"]
        """
    )

    solution = c.yaml_join(
        f"""
        apiVersion: batch/v1
        kind: Job
        metadata:
          name: {job}
          namespace: {ctx.namespace}
        spec:
          backoffLimit: 2
          template:
            metadata:
              labels:
                job: {job}
            spec:
              restartPolicy: Never
              containers:
              - name: migrate
                image: {c.BUSYBOX}
                command: ["sh", "-c", "echo migration complete; exit 0"]
        """
    )

    description = c.dedent(
        f"""
        Job `{job}` in namespace `{ctx.namespace}` never completes: the
        container command exits non-zero and the Job exhausts its backoff limit.

        - The migration command should succeed. Replace the failing command with
          one that prints `migration complete` and exits `0`.
        - Jobs are immutable in many fields, so delete and recreate `{job}`
          after fixing it.
        - The Job must reach **Complete** (one successful completion).
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Job {job} reports Complete",
            c.dedent(
                f"""
                job_complete {job}
                """
            ),
            weight=2.0,
        ),
        make_requirement(
            "R2",
            f"Job {job} has 1 succeeded pod",
            c.chk_field_eq("job", job, "{.status.succeeded}", "1"),
            weight=1.0,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.JOBS,
        mode=Mode.TROUBLESHOOT,
        title=f"Make the {job} Job complete",
        namespace=ctx.namespace,
        est_minutes=7,
        description_md=description,
        requirements=reqs,
        setup_yaml=setup,
        solution_yaml=solution,
        solution_notes="Replace `exit 1` with a successful command; recreate the Job.",
        hints=[
            "kubectl -n NS get job JOB -o wide",
            "kubectl -n NS logs job/JOB",
            "kubectl -n NS delete job JOB  # then re-apply fixed manifest",
        ],
    )


def create_parallel_job(ctx: TaskContext) -> Task:
    app = c.pick_name(ctx.rng)
    job = f"{app}-batch"

    solution = c.yaml_join(
        f"""
        apiVersion: batch/v1
        kind: Job
        metadata:
          name: {job}
          namespace: {ctx.namespace}
        spec:
          completions: 4
          parallelism: 2
          backoffLimit: 4
          template:
            metadata:
              labels:
                job: {job}
            spec:
              restartPolicy: Never
              containers:
              - name: worker
                image: {c.BUSYBOX}
                command: ["sh", "-c", "echo processing; sleep 3"]
        """
    )

    description = c.dedent(
        f"""
        In namespace `{ctx.namespace}`, create a Job `{job}` that runs a batch
        workload:

        - Image `{c.BUSYBOX}`, container `worker`, command
          `["sh", "-c", "echo processing; sleep 3"]`.
        - `completions: 4`
        - `parallelism: 2`
        - `restartPolicy: Never`

        The Job must run to **Complete**.
        """
    )

    reqs = [
        make_requirement(
            "R1",
            f"Job {job} has completions=4 and parallelism=2",
            c.dedent(
                f"""
                field_eq job {job} '{{.spec.completions}}' '4' \\
                  && field_eq job {job} '{{.spec.parallelism}}' '2'
                """
            ),
            weight=1.5,
        ),
        make_requirement(
            "R2",
            f"Job {job} restartPolicy is Never",
            c.chk_field_eq(
                "job", job, "{.spec.template.spec.restartPolicy}", "Never"
            ),
            weight=1.0,
        ),
        make_requirement(
            "R3",
            f"Job {job} reports Complete",
            c.dedent(
                f"""
                job_complete {job}
                """
            ),
            weight=1.5,
        ),
    ]

    return Task(
        id=ctx.task_id,
        topic=Topic.JOBS,
        mode=Mode.CREATE,
        title=f"Create a parallel batch Job {job}",
        namespace=ctx.namespace,
        est_minutes=8,
        description_md=description,
        requirements=reqs,
        solution_yaml=solution,
        hints=[
            "kubectl -n NS create job JOB --image=busybox:1.36 --dry-run=client -o yaml",
            "Add spec.completions / spec.parallelism manually",
        ],
    )


TEMPLATES = [
    TemplateSpec(
        key="jobs.troubleshoot.failing_command",
        topic=Topic.JOBS,
        mode=Mode.TROUBLESHOOT,
        est_minutes=7,
        builder=troubleshoot_failing_command,
        weight=1.5,
    ),
    TemplateSpec(
        key="jobs.create.parallel",
        topic=Topic.JOBS,
        mode=Mode.CREATE,
        est_minutes=8,
        builder=create_parallel_job,
        weight=1.6,
    ),
]
