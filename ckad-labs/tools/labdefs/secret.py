"""Progressive labs: Secret."""

from __future__ import annotations

from .common import BUSYBOX
from .model import Lab, Req, dd, yaml_join

TOPIC = "Secret"
TDIR = "04-secret"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="Secret (Beginner): Env var from a Secret",
        namespace="lab-secret-beginner",
        est_minutes=6,
        scenario=dd(
            f"""
            In namespace `lab-secret-beginner`:

            1. Create an Opaque Secret `db-cred` with key `DB_PASSWORD=s3cr3t`.
            2. Create a Pod `app` (image `{BUSYBOX}`, command
               `["sh","-c","test -n \\"$DB_PASSWORD\\" && sleep 3600"]`) that
               injects `DB_PASSWORD` from the Secret via `secretKeyRef`.
            """
        ),
        requirements=[
            Req("Secret `db-cred` has key DB_PASSWORD",
                "field_nonempty secret db-cred '{.data.DB_PASSWORD}'"),
            Req("Pod `app` injects DB_PASSWORD from the Secret",
                "field_eq pod app '{.spec.containers[0].env[0].valueFrom.secretKeyRef.name}' 'db-cred'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Secret
            metadata:
              name: db-cred
              namespace: lab-secret-beginner
            type: Opaque
            stringData:
              DB_PASSWORD: s3cr3t
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: lab-secret-beginner
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","test -n \\"$DB_PASSWORD\\" && sleep 3600"]
                env:
                - name: DB_PASSWORD
                  valueFrom:
                    secretKeyRef:
                      name: db-cred
                      key: DB_PASSWORD
            """
        ),
        imperative=[
            "kubectl -n lab-secret-beginner create secret generic db-cred --from-literal=DB_PASSWORD=s3cr3t",
        ],
        hints=[
            "`kubectl create secret generic ... --from-literal=` creates an Opaque secret.",
            "`stringData` lets you write plain text in YAML (auto base64-encoded).",
            "Inject with `env[].valueFrom.secretKeyRef`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="Secret (Intermediate): Load all keys with envFrom",
        namespace="lab-secret-intermediate",
        est_minutes=7,
        scenario=dd(
            f"""
            In namespace `lab-secret-intermediate`:

            1. Create an Opaque Secret `api-cred` with `API_USER=svc` and
               `API_KEY=abcd1234`.
            2. Create a Pod `app` (image `{BUSYBOX}`, command
               `["sh","-c","echo $API_USER; sleep 3600"]`) that loads all keys
               using `envFrom.secretRef`.
            """
        ),
        requirements=[
            Req("Secret `api-cred` has API_USER and API_KEY",
                dd(
                    """
                    field_nonempty secret api-cred '{.data.API_USER}' \\
                      && field_nonempty secret api-cred '{.data.API_KEY}'
                    """
                )),
            Req("Pod `app` uses envFrom secretRef api-cred",
                "field_eq pod app '{.spec.containers[0].envFrom[0].secretRef.name}' 'api-cred'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Secret
            metadata:
              name: api-cred
              namespace: lab-secret-intermediate
            type: Opaque
            stringData:
              API_USER: svc
              API_KEY: abcd1234
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: lab-secret-intermediate
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","echo $API_USER; sleep 3600"]
                envFrom:
                - secretRef:
                    name: api-cred
            """
        ),
        imperative=[
            "kubectl -n lab-secret-intermediate create secret generic api-cred --from-literal=API_USER=svc --from-literal=API_KEY=abcd1234",
        ],
        hints=[
            "`envFrom.secretRef` mirrors `configMapRef` but for Secrets.",
            "All keys become env vars named after the keys.",
            "`kubectl explain pod.spec.containers.envFrom.secretRef`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="Secret (Advanced): Mount a Secret as a read-only volume",
        namespace="lab-secret-advanced",
        est_minutes=9,
        scenario=dd(
            f"""
            In namespace `lab-secret-advanced`:

            1. Create an Opaque Secret `tls-meta` with key `token=xyz789`.
            2. Create a Pod `app` (image `{BUSYBOX}`, command
               `["sh","-c","cat /etc/secret/token; sleep 3600"]`) that mounts
               the Secret as a **read-only** volume at `/etc/secret`.
            """
        ),
        requirements=[
            Req("Secret `tls-meta` has key token",
                "field_nonempty secret tls-meta '{.data.token}'"),
            Req("Pod `app` volume is backed by Secret tls-meta",
                "field_eq pod app '{.spec.volumes[0].secret.secretName}' 'tls-meta'"),
            Req("Secret volume mounted read-only at /etc/secret",
                dd(
                    """
                    field_eq pod app '{.spec.containers[0].volumeMounts[0].mountPath}' '/etc/secret' \\
                      && field_eq pod app '{.spec.containers[0].volumeMounts[0].readOnly}' 'true'
                    """
                )),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Secret
            metadata:
              name: tls-meta
              namespace: lab-secret-advanced
            type: Opaque
            stringData:
              token: xyz789
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: lab-secret-advanced
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","cat /etc/secret/token; sleep 3600"]
                volumeMounts:
                - name: secret-vol
                  mountPath: /etc/secret
                  readOnly: true
              volumes:
              - name: secret-vol
                secret:
                  secretName: tls-meta
            """
        ),
        hints=[
            "Define `volumes[].secret.secretName` and a matching `volumeMounts`.",
            "Set `readOnly: true` on the volumeMount.",
            "Each Secret key becomes a file under the mount path.",
        ],
    ),
]
