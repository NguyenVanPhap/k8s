"""Progressive labs: Jobs."""

from __future__ import annotations

from .common import BUSYBOX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Jobs"
TDIR = "12-jobs"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Jobs (Beginner): A single-completion Job",
        namespace="lab-jobs-beginner",
        est_minutes=6,
        scenario=dd(
            f"""
            In namespace `lab-jobs-beginner`, create a Job `hello`
            (image `{BUSYBOX}`, container `hello`, command
            `["sh","-c","echo done"]`, `restartPolicy: Never`). It must run to
            Complete.
            """
        ),
        requirements=[
            Req("Job `hello` restartPolicy is Never",
                "field_eq job hello '{.spec.template.spec.restartPolicy}' 'Never'"),
            Req("Job `hello` reaches Complete", "job_complete hello"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: Job
            metadata:
              name: hello
              namespace: lab-jobs-beginner
            spec:
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: hello
                    image: {BUSYBOX}
                    command: ["sh","-c","echo done"]
            """
        ),
        imperative=[
            "kubectl -n lab-jobs-beginner create job hello --image=busybox:1.36 -- sh -c 'echo done'",
        ],
        hints=[
            "`kubectl create job hello --image=busybox:1.36 -- sh -c 'echo done'`.",
            "Jobs require `restartPolicy: Never` or `OnFailure`.",
            "Watch with `kubectl -n lab-jobs-beginner get job hello -w`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Jobs (Intermediate): Parallelism and completions",
        namespace="lab-jobs-intermediate",
        est_minutes=8,
        scenario=dd(
            f"""
            In namespace `lab-jobs-intermediate`, create a Job `batch`
            (image `{BUSYBOX}`, container `worker`, command
            `["sh","-c","echo work; sleep 2"]`, `restartPolicy: Never`) with
            `completions: 6` and `parallelism: 3`. It must run to Complete.
            """
        ),
        requirements=[
            Req("Job `batch` has completions=6 and parallelism=3",
                dd(
                    """
                    field_eq job batch '{.spec.completions}' '6' \\
                      && field_eq job batch '{.spec.parallelism}' '3'
                    """
                )),
            Req("Job `batch` reaches Complete", "job_complete batch"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: Job
            metadata:
              name: batch
              namespace: lab-jobs-intermediate
            spec:
              completions: 6
              parallelism: 3
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: worker
                    image: {BUSYBOX}
                    command: ["sh","-c","echo work; sleep 2"]
            """
        ),
        hints=[
            "`completions` is total successful pods; `parallelism` is concurrency.",
            "These fields live under `spec` (not the pod template).",
            "`kubectl explain job.spec`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Jobs (Advanced): backoffLimit and activeDeadlineSeconds",
        namespace="lab-jobs-advanced",
        est_minutes=9,
        scenario=dd(
            f"""
            In namespace `lab-jobs-advanced`, create a Job `bounded`
            (image `{BUSYBOX}`, container `worker`, command
            `["sh","-c","echo ok"]`, `restartPolicy: Never`) with
            `backoffLimit: 2` and `activeDeadlineSeconds: 60`. It must Complete.
            """
        ),
        requirements=[
            Req("Job `bounded` backoffLimit is 2",
                "field_eq job bounded '{.spec.backoffLimit}' '2'"),
            Req("Job `bounded` activeDeadlineSeconds is 60",
                "field_eq job bounded '{.spec.activeDeadlineSeconds}' '60'"),
            Req("Job `bounded` reaches Complete", "job_complete bounded"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: Job
            metadata:
              name: bounded
              namespace: lab-jobs-advanced
            spec:
              backoffLimit: 2
              activeDeadlineSeconds: 60
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: worker
                    image: {BUSYBOX}
                    command: ["sh","-c","echo ok"]
            """
        ),
        hints=[
            "`backoffLimit` caps retries before the Job is marked Failed.",
            "`activeDeadlineSeconds` is a hard wall-clock limit for the Job.",
            "Both are top-level fields under `job.spec`.",
        ],
    ),
]
