"""Progressive labs: PVC."""

from __future__ import annotations

from .common import BUSYBOX
from .model import Lab, Req, dd, yaml_join

TOPIC = "PVC"
TDIR = "14-pvc"

_NOTE = "Requires a default StorageClass (Docker Desktop / kind / minikube provide one)."

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="PVC (Beginner): Create and bind a claim",
        namespace="lab-pvc-beginner",
        est_minutes=6,
        scenario=dd(
            f"""
            {_NOTE}

            In namespace `lab-pvc-beginner`, create a PersistentVolumeClaim
            `data` requesting `128Mi` with `accessModes: [ReadWriteOnce]`
            (use the default StorageClass). It must become `Bound`.
            """
        ),
        requirements=[
            Req("PVC `data` requests 128Mi ReadWriteOnce",
                dd(
                    """
                    field_eq pvc data '{.spec.resources.requests.storage}' '128Mi' \\
                      && field_contains pvc data '{.spec.accessModes[0]}' 'ReadWriteOnce'
                    """
                )),
            Req("PVC `data` is Bound", "pvc_bound data"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: data
              namespace: lab-pvc-beginner
            spec:
              accessModes:
              - ReadWriteOnce
              resources:
                requests:
                  storage: 128Mi
            """
        ),
        hints=[
            "Omitting `storageClassName` uses the cluster default.",
            "A PVC stays Pending until a PV binds (dynamic provisioning is automatic).",
            "`kubectl -n lab-pvc-beginner get pvc data`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="PVC (Intermediate): Mount a claim in a Pod",
        namespace="lab-pvc-intermediate",
        est_minutes=8,
        scenario=dd(
            f"""
            {_NOTE}

            In namespace `lab-pvc-intermediate`:

            1. Create a PVC `data` (`256Mi`, `ReadWriteOnce`).
            2. Create a Pod `writer` (image `{BUSYBOX}`, command
               `["sh","-c","echo hi > /srv/out.txt; sleep 3600"]`) that mounts
               the PVC at `/srv`.
            """
        ),
        requirements=[
            Req("PVC `data` is Bound", "pvc_bound data"),
            Req("Pod `writer` mounts PVC data at /srv",
                dd(
                    """
                    field_eq pod writer '{.spec.volumes[0].persistentVolumeClaim.claimName}' 'data' \\
                      && field_eq pod writer '{.spec.containers[0].volumeMounts[0].mountPath}' '/srv'
                    """
                )),
            Req("Pod `writer` is Running", "pod_running writer"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: data
              namespace: lab-pvc-intermediate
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
              name: writer
              namespace: lab-pvc-intermediate
              labels:
                app: writer
            spec:
              containers:
              - name: writer
                image: {BUSYBOX}
                command: ["sh","-c","echo hi > /srv/out.txt; sleep 3600"]
                volumeMounts:
                - name: data
                  mountPath: /srv
              volumes:
              - name: data
                persistentVolumeClaim:
                  claimName: data
            """
        ),
        hints=[
            "Reference the claim with `volumes[].persistentVolumeClaim.claimName`.",
            "The Pod stays Pending until the PVC is Bound.",
            "`kubectl explain pod.spec.volumes.persistentVolumeClaim`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="PVC (Advanced): Persisted data survives Pod restart",
        namespace="lab-pvc-advanced",
        est_minutes=10,
        scenario=dd(
            f"""
            {_NOTE}

            In namespace `lab-pvc-advanced`:

            1. Create a PVC `state` (`256Mi`, `ReadWriteOnce`).
            2. Create a Deployment `keeper` (1 replica, image `{BUSYBOX}`,
               container `keeper`, command
               `["sh","-c","echo persisted >> /data/log.txt; sleep 3600"]`,
               label `app=keeper`) that mounts PVC `state` at `/data`.
            """
        ),
        requirements=[
            Req("PVC `state` is Bound", "pvc_bound state"),
            Req("Deployment `keeper` mounts PVC state at /data",
                dd(
                    """
                    field_eq deployment keeper '{.spec.template.spec.volumes[0].persistentVolumeClaim.claimName}' 'state' \\
                      && field_eq deployment keeper '{.spec.template.spec.containers[0].volumeMounts[0].mountPath}' '/data'
                    """
                )),
            Req("Deployment `keeper` is available", "deploy_available keeper"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: state
              namespace: lab-pvc-advanced
            spec:
              accessModes:
              - ReadWriteOnce
              resources:
                requests:
                  storage: 256Mi
            """,
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: keeper
              namespace: lab-pvc-advanced
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: keeper
              template:
                metadata:
                  labels:
                    app: keeper
                spec:
                  containers:
                  - name: keeper
                    image: {BUSYBOX}
                    command: ["sh","-c","echo persisted >> /data/log.txt; sleep 3600"]
                    volumeMounts:
                    - name: state
                      mountPath: /data
                  volumes:
                  - name: state
                    persistentVolumeClaim:
                      claimName: state
            """
        ),
        hints=[
            "The PVC volume is declared in the Pod template (`spec.template.spec.volumes`).",
            "ReadWriteOnce allows a single node to mount read-write - fine for 1 replica.",
            "Delete the Pod and confirm `/data/log.txt` keeps growing (data persists).",
        ],
    ),
]
