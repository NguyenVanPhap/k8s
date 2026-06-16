"""Progressive labs: Init Containers."""

from __future__ import annotations

from .common import BUSYBOX, NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Init Containers"
TDIR = "11-init-containers"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Init Containers (Beginner): One init that waits",
        namespace="lab-init-beginner",
        est_minutes=7,
        scenario=dd(
            f"""
            In namespace `lab-init-beginner`, create a Pod `app`
            (label `app=app`) with:

            - an init container `wait` (`{BUSYBOX}`,
              `["sh","-c","sleep 5"]`)
            - a main container `app` (`{NGINX}`, port 80)

            The Pod becomes Ready only after the init container completes.
            """
        ),
        requirements=[
            Req("Pod `app` has an init container named wait",
                "field_eq pod app '{.spec.initContainers[0].name}' 'wait'"),
            Req("Init container completed (exit 0)", "init_completed app"),
            Req("Pod `app` is Ready", "pod_ready app"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: lab-init-beginner
              labels:
                app: app
            spec:
              initContainers:
              - name: wait
                image: {BUSYBOX}
                command: ["sh","-c","sleep 5"]
              containers:
              - name: app
                image: {NGINX}
                ports:
                - containerPort: 80
            """
        ),
        hints=[
            "Init containers run to completion, in order, before app containers.",
            "Use `spec.initContainers` (a sibling of `spec.containers`).",
            "`kubectl explain pod.spec.initContainers`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Init Containers (Intermediate): Init writes a shared file",
        namespace="lab-init-intermediate",
        est_minutes=9,
        scenario=dd(
            f"""
            In namespace `lab-init-intermediate`, create a Pod `web`
            (label `app=web`) where an init container seeds content that the
            main container serves:

            - emptyDir volume `content` mounted at `/work` in both
            - init `seed` (`{BUSYBOX}`,
              `["sh","-c","echo seeded > /work/index.html"]`)
            - main `web` (`{BUSYBOX}`,
              `["sh","-c","cat /work/index.html; sleep 3600"]`)
            """
        ),
        requirements=[
            Req("Init container `seed` mounts content at /work",
                "field_eq pod web '{.spec.initContainers[?(@.name==\"seed\")].volumeMounts[0].mountPath}' '/work'"),
            Req("Main container `web` mounts content at /work",
                "field_eq pod web '{.spec.containers[?(@.name==\"web\")].volumeMounts[0].mountPath}' '/work'"),
            Req("Init completed and Pod is Ready",
                "init_completed web && pod_ready web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: lab-init-intermediate
              labels:
                app: web
            spec:
              initContainers:
              - name: seed
                image: {BUSYBOX}
                command: ["sh","-c","echo seeded > /work/index.html"]
                volumeMounts:
                - name: content
                  mountPath: /work
              containers:
              - name: web
                image: {BUSYBOX}
                command: ["sh","-c","cat /work/index.html; sleep 3600"]
                volumeMounts:
                - name: content
                  mountPath: /work
              volumes:
              - name: content
                emptyDir: {{}}
            """
        ),
        hints=[
            "Both the init and main container mount the same emptyDir.",
            "The init writes the file; the main reads it after init completes.",
            "If the main can't find the file, check the mountPath matches.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Init Containers (Advanced): Two ordered inits",
        namespace="lab-init-advanced",
        est_minutes=10,
        scenario=dd(
            f"""
            In namespace `lab-init-advanced`, create a Pod `app`
            (label `app=app`) with two init containers that run in order, then
            a main container:

            - init `step1` (`{BUSYBOX}`, `["sh","-c","echo one > /work/a"]`)
            - init `step2` (`{BUSYBOX}`,
              `["sh","-c","test -f /work/a && echo two > /work/b"]`)
            - main `app` (`{BUSYBOX}`,
              `["sh","-c","cat /work/a /work/b; sleep 3600"]`)

            All share emptyDir `work` at `/work`.
            """
        ),
        requirements=[
            Req("Pod has init containers step1 then step2 in order",
                dd(
                    """
                    field_eq pod app '{.spec.initContainers[0].name}' 'step1' \\
                      && field_eq pod app '{.spec.initContainers[1].name}' 'step2'
                    """
                )),
            Req("All init containers completed", "init_completed app"),
            Req("Pod `app` is Ready", "pod_ready app"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: lab-init-advanced
              labels:
                app: app
            spec:
              initContainers:
              - name: step1
                image: {BUSYBOX}
                command: ["sh","-c","echo one > /work/a"]
                volumeMounts:
                - name: work
                  mountPath: /work
              - name: step2
                image: {BUSYBOX}
                command: ["sh","-c","test -f /work/a && echo two > /work/b"]
                volumeMounts:
                - name: work
                  mountPath: /work
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","cat /work/a /work/b; sleep 3600"]
                volumeMounts:
                - name: work
                  mountPath: /work
              volumes:
              - name: work
                emptyDir: {{}}
            """
        ),
        hints=[
            "Init containers run sequentially in the order listed.",
            "step2 depends on step1's output file - order matters.",
            "Inspect progress with `kubectl describe pod app` (Init: phases).",
        ],
    ),
]
