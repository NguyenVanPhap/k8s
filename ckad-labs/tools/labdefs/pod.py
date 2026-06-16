"""Progressive labs: Pod."""

from __future__ import annotations

from .common import BUSYBOX, NGINX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Pod"
TDIR = "01-pod"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Pod (Beginner): Run a single Pod",
        namespace="lab-pod-beginner",
        est_minutes=5,
        scenario=dd(
            f"""
            Run a single Pod named `web` using image `{NGINX}` in namespace
            `lab-pod-beginner`. The Pod should expose container port `80` and
            carry the label `app=web`.
            """
        ),
        requirements=[
            Req("Pod `web` exists", "res_exists pod web"),
            Req("Pod `web` uses image " + NGINX,
                f"field_eq pod web '{{.spec.containers[0].image}}' '{NGINX}'"),
            Req("Pod `web` has label app=web",
                "field_eq pod web '{.metadata.labels.app}' 'web'"),
            Req("Pod `web` is Running", "pod_running web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: lab-pod-beginner
              labels:
                app: web
            spec:
              containers:
              - name: web
                image: {NGINX}
                ports:
                - containerPort: 80
            """
        ),
        imperative=[
            "kubectl -n lab-pod-beginner run web --image=nginx:1.27 --port=80 --labels=app=web",
        ],
        hints=[
            "`kubectl run` can create a single Pod imperatively.",
            "Add `--port=80 --labels=app=web` to set the port and label in one shot.",
            "Declarative: `kubectl run web --image=nginx:1.27 --port=80 --labels=app=web --dry-run=client -o yaml > pod.yaml`, then `kubectl apply -f pod.yaml`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Pod (Intermediate): Env vars, labels and resources",
        namespace="lab-pod-intermediate",
        est_minutes=8,
        scenario=dd(
            f"""
            Create a Pod named `api` (image `{BUSYBOX}`) in namespace
            `lab-pod-intermediate` that:

            - runs the command `["sh","-c","echo $TIER-$REGION; sleep 3600"]`
            - sets env vars `TIER=backend` and `REGION=eu`
            - has labels `app=api` and `tier=backend`
            - declares resource requests `cpu=50m`, `memory=32Mi`
            """
        ),
        requirements=[
            Req("Pod `api` has env TIER=backend",
                "field_eq pod api '{.spec.containers[0].env[?(@.name==\"TIER\")].value}' 'backend'"),
            Req("Pod `api` has env REGION=eu",
                "field_eq pod api '{.spec.containers[0].env[?(@.name==\"REGION\")].value}' 'eu'"),
            Req("Pod `api` has labels app=api and tier=backend",
                dd(
                    """
                    field_eq pod api '{.metadata.labels.app}' 'api' \\
                      && field_eq pod api '{.metadata.labels.tier}' 'backend'
                    """
                )),
            Req("Pod `api` requests cpu=50m and memory=32Mi",
                dd(
                    """
                    field_eq pod api '{.spec.containers[0].resources.requests.cpu}' '50m' \\
                      && field_eq pod api '{.spec.containers[0].resources.requests.memory}' '32Mi'
                    """
                )),
            Req("Pod `api` is Running", "pod_running api"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: api
              namespace: lab-pod-intermediate
              labels:
                app: api
                tier: backend
            spec:
              containers:
              - name: api
                image: {BUSYBOX}
                command: ["sh","-c","echo $TIER-$REGION; sleep 3600"]
                env:
                - name: TIER
                  value: backend
                - name: REGION
                  value: eu
                resources:
                  requests:
                    cpu: 50m
                    memory: 32Mi
            """
        ),
        hints=[
            "Generate a base Pod with `kubectl run api --image=busybox:1.36 --dry-run=client -o yaml`.",
            "Add `env:` entries with name/value, and `resources.requests` under the container.",
            "`kubectl explain pod.spec.containers.env` and `.resources` show the exact fields.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Pod (Advanced): command/args and securityContext",
        namespace="lab-pod-advanced",
        est_minutes=9,
        scenario=dd(
            f"""
            Create a Pod named `secure` (image `{BUSYBOX}`) in namespace
            `lab-pod-advanced` that:

            - uses `command: ["sh","-c"]` and `args: ["id; sleep 3600"]`
            - runs as non-root with `runAsUser: 1000` (pod-level securityContext)
            - sets container `securityContext.allowPrivilegeEscalation: false`
            - has `restartPolicy: OnFailure`
            """
        ),
        requirements=[
            Req("Pod `secure` runAsUser is 1000",
                "field_eq pod secure '{.spec.securityContext.runAsUser}' '1000'"),
            Req("Container disables privilege escalation",
                "field_eq pod secure '{.spec.containers[0].securityContext.allowPrivilegeEscalation}' 'false'"),
            Req("Pod uses command sh -c and args",
                dd(
                    """
                    field_eq pod secure '{.spec.containers[0].command[0]}' 'sh' \\
                      && field_contains pod secure '{.spec.containers[0].args[0]}' 'sleep 3600'
                    """
                )),
            Req("Pod restartPolicy is OnFailure",
                "field_eq pod secure '{.spec.restartPolicy}' 'OnFailure'"),
            Req("Pod `secure` is Running", "pod_running secure"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: secure
              namespace: lab-pod-advanced
              labels:
                app: secure
            spec:
              restartPolicy: OnFailure
              securityContext:
                runAsUser: 1000
              containers:
              - name: secure
                image: {BUSYBOX}
                command: ["sh","-c"]
                args: ["id; sleep 3600"]
                securityContext:
                  allowPrivilegeEscalation: false
            """
        ),
        hints=[
            "Pod-level `securityContext.runAsUser` differs from the container-level one.",
            "`command` overrides ENTRYPOINT; `args` overrides CMD.",
            "See `kubectl explain pod.spec.securityContext` and `pod.spec.containers.securityContext`.",
        ],
    ),
]
