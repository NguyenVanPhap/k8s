"""Progressive labs: CronJobs."""

from __future__ import annotations

from .common import BUSYBOX
from .model import Lab, Req, dd, yaml_join

TOPIC = "CronJobs"
TDIR = "13-cronjobs"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="CronJobs (Beginner): A scheduled job",
        namespace="lab-cron-beginner",
        est_minutes=6,
        scenario=dd(
            f"""
            In namespace `lab-cron-beginner`, create a CronJob `report`
            that runs every 5 minutes (`*/5 * * * *`), image `{BUSYBOX}`,
            container `report`, command `["sh","-c","echo report"]`, job pods
            using `restartPolicy: OnFailure`.
            """
        ),
        requirements=[
            Req("CronJob `report` schedule is */5 * * * *",
                "field_eq cronjob report '{.spec.schedule}' '*/5 * * * *'"),
            Req("Job template restartPolicy is OnFailure",
                "field_eq cronjob report '{.spec.jobTemplate.spec.template.spec.restartPolicy}' 'OnFailure'"),
            Req("CronJob `report` exists", "cronjob_exists report"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: CronJob
            metadata:
              name: report
              namespace: lab-cron-beginner
            spec:
              schedule: "*/5 * * * *"
              jobTemplate:
                spec:
                  template:
                    spec:
                      restartPolicy: OnFailure
                      containers:
                      - name: report
                        image: {BUSYBOX}
                        command: ["sh","-c","echo report"]
            """
        ),
        imperative=[
            "kubectl -n lab-cron-beginner create cronjob report --image=busybox:1.36 --schedule='*/5 * * * *' -- sh -c 'echo report'",
        ],
        hints=[
            "`kubectl create cronjob ... --schedule='*/5 * * * *'`.",
            "A cron schedule has exactly 5 space-separated fields.",
            "`kubectl explain cronjob.spec`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="CronJobs (Intermediate): Concurrency and history limits",
        namespace="lab-cron-intermediate",
        est_minutes=8,
        scenario=dd(
            f"""
            In namespace `lab-cron-intermediate`, create a CronJob `nightly`
            (`schedule: "0 2 * * *"`, image `{BUSYBOX}`, container `job`,
            command `["sh","-c","echo nightly"]`, `restartPolicy: OnFailure`)
            with:

            - `concurrencyPolicy: Forbid`
            - `successfulJobsHistoryLimit: 3`
            - `failedJobsHistoryLimit: 1`
            """
        ),
        requirements=[
            Req("CronJob `nightly` concurrencyPolicy is Forbid",
                "field_eq cronjob nightly '{.spec.concurrencyPolicy}' 'Forbid'"),
            Req("History limits are 3 (success) and 1 (failed)",
                dd(
                    """
                    field_eq cronjob nightly '{.spec.successfulJobsHistoryLimit}' '3' \\
                      && field_eq cronjob nightly '{.spec.failedJobsHistoryLimit}' '1'
                    """
                )),
            Req("CronJob `nightly` exists", "cronjob_exists nightly"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: CronJob
            metadata:
              name: nightly
              namespace: lab-cron-intermediate
            spec:
              schedule: "0 2 * * *"
              concurrencyPolicy: Forbid
              successfulJobsHistoryLimit: 3
              failedJobsHistoryLimit: 1
              jobTemplate:
                spec:
                  template:
                    spec:
                      restartPolicy: OnFailure
                      containers:
                      - name: job
                        image: {BUSYBOX}
                        command: ["sh","-c","echo nightly"]
            """
        ),
        hints=[
            "`concurrencyPolicy: Forbid` skips a run if the previous one is still active.",
            "History limits control how many finished Jobs are retained.",
            "All three are top-level under `cronjob.spec`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="CronJobs (Advanced): Suspend and startingDeadlineSeconds",
        namespace="lab-cron-advanced",
        est_minutes=8,
        scenario=dd(
            f"""
            In namespace `lab-cron-advanced`, create a CronJob `maint`
            (`schedule: "*/10 * * * *"`, image `{BUSYBOX}`, container `job`,
            command `["sh","-c","echo maint"]`, `restartPolicy: OnFailure`)
            that is initially **suspended** (`suspend: true`) and sets
            `startingDeadlineSeconds: 120`.
            """
        ),
        requirements=[
            Req("CronJob `maint` is suspended",
                "field_eq cronjob maint '{.spec.suspend}' 'true'"),
            Req("startingDeadlineSeconds is 120",
                "field_eq cronjob maint '{.spec.startingDeadlineSeconds}' '120'"),
            Req("CronJob `maint` exists", "cronjob_exists maint"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: CronJob
            metadata:
              name: maint
              namespace: lab-cron-advanced
            spec:
              schedule: "*/10 * * * *"
              suspend: true
              startingDeadlineSeconds: 120
              jobTemplate:
                spec:
                  template:
                    spec:
                      restartPolicy: OnFailure
                      containers:
                      - name: job
                        image: {BUSYBOX}
                        command: ["sh","-c","echo maint"]
            """
        ),
        hints=[
            "`suspend: true` stops new Jobs from being scheduled.",
            "`startingDeadlineSeconds` bounds how late a missed run may start.",
            "Resume later with `kubectl patch cronjob maint -p '{\"spec\":{\"suspend\":false}}'`.",
        ],
    ),
]
