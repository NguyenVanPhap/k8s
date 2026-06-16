"""Progressive labs: ConfigMap."""

from __future__ import annotations

from .common import BUSYBOX
from .model import Lab, Req, dd, yaml_join

TOPIC = "ConfigMap"
TDIR = "03-configmap"

LABS = [
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="beginner",
        topic_label=TOPIC,
        title="ConfigMap (Beginner): Single env var from a ConfigMap",
        namespace="lab-cm-beginner",
        est_minutes=6,
        scenario=dd(
            f"""
            In namespace `lab-cm-beginner`:

            1. Create a ConfigMap `app-config` with key `LOG_LEVEL=debug`.
            2. Create a Pod `app` (image `{BUSYBOX}`, command
               `["sh","-c","echo $LOG_LEVEL; sleep 3600"]`) that injects
               `LOG_LEVEL` as an env var via `configMapKeyRef`.
            """
        ),
        requirements=[
            Req("ConfigMap `app-config` has LOG_LEVEL=debug",
                "field_eq configmap app-config '{.data.LOG_LEVEL}' 'debug'"),
            Req("Pod `app` injects LOG_LEVEL from the ConfigMap",
                "field_eq pod app '{.spec.containers[0].env[0].valueFrom.configMapKeyRef.name}' 'app-config'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: app-config
              namespace: lab-cm-beginner
            data:
              LOG_LEVEL: debug
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: lab-cm-beginner
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","echo $LOG_LEVEL; sleep 3600"]
                env:
                - name: LOG_LEVEL
                  valueFrom:
                    configMapKeyRef:
                      name: app-config
                      key: LOG_LEVEL
            """
        ),
        imperative=[
            "kubectl -n lab-cm-beginner create configmap app-config --from-literal=LOG_LEVEL=debug",
        ],
        hints=[
            "Create the ConfigMap with `--from-literal=LOG_LEVEL=debug`.",
            "In the Pod, use `env[].valueFrom.configMapKeyRef` with name and key.",
            "`kubectl explain pod.spec.containers.env.valueFrom.configMapKeyRef`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="intermediate",
        topic_label=TOPIC,
        title="ConfigMap (Intermediate): Load all keys with envFrom",
        namespace="lab-cm-intermediate",
        est_minutes=7,
        scenario=dd(
            f"""
            In namespace `lab-cm-intermediate`:

            1. Create a ConfigMap `settings` with `GREETING=hello` and
               `TIER=backend`.
            2. Create a Pod `app` (image `{BUSYBOX}`, command
               `["sh","-c","echo $GREETING $TIER; sleep 3600"]`) that loads
               **all** keys from `settings` using `envFrom`.
            """
        ),
        requirements=[
            Req("ConfigMap `settings` has GREETING=hello and TIER=backend",
                dd(
                    """
                    field_eq configmap settings '{.data.GREETING}' 'hello' \\
                      && field_eq configmap settings '{.data.TIER}' 'backend'
                    """
                )),
            Req("Pod `app` uses envFrom configMapRef settings",
                "field_eq pod app '{.spec.containers[0].envFrom[0].configMapRef.name}' 'settings'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: settings
              namespace: lab-cm-intermediate
            data:
              GREETING: hello
              TIER: backend
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: lab-cm-intermediate
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","echo $GREETING $TIER; sleep 3600"]
                envFrom:
                - configMapRef:
                    name: settings
            """
        ),
        imperative=[
            "kubectl -n lab-cm-intermediate create configmap settings --from-literal=GREETING=hello --from-literal=TIER=backend",
        ],
        hints=[
            "`envFrom` imports every key as an env var (no per-key mapping).",
            "Under the container: `envFrom: [{configMapRef: {name: settings}}]`.",
            "`kubectl explain pod.spec.containers.envFrom`.",
        ],
    ),
    Lab(
        track="labs",
        topic_dir=TDIR,
        level="advanced",
        topic_label=TOPIC,
        title="ConfigMap (Advanced): Mount as a volume with subPath",
        namespace="lab-cm-advanced",
        est_minutes=9,
        scenario=dd(
            f"""
            In namespace `lab-cm-advanced`:

            1. Create a ConfigMap `web-content` with key `index.html` whose
               value is `Hello CKAD`.
            2. Create a Pod `web` (image `{BUSYBOX}`, command
               `["sh","-c","cat /usr/share/web/index.html; sleep 3600"]`) that
               mounts the ConfigMap so the file appears at
               `/usr/share/web/index.html` (use a volume; `subPath` is fine).
            """
        ),
        requirements=[
            Req("ConfigMap `web-content` has key index.html",
                "field_contains configmap web-content '{.data.index\\.html}' 'Hello CKAD'"),
            Req("Pod `web` mounts a volume backed by ConfigMap web-content",
                "field_eq pod web '{.spec.volumes[0].configMap.name}' 'web-content'"),
            Req("Volume mounts under /usr/share/web",
                "field_contains pod web '{.spec.containers[0].volumeMounts[0].mountPath}' '/usr/share/web'"),
            Req("Pod `web` is Running", "pod_running web"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: web-content
              namespace: lab-cm-advanced
            data:
              index.html: "Hello CKAD"
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: lab-cm-advanced
              labels:
                app: web
            spec:
              containers:
              - name: web
                image: {BUSYBOX}
                command: ["sh","-c","cat /usr/share/web/index.html; sleep 3600"]
                volumeMounts:
                - name: content
                  mountPath: /usr/share/web/index.html
                  subPath: index.html
              volumes:
              - name: content
                configMap:
                  name: web-content
            """
        ),
        hints=[
            "Define a `volumes[].configMap` and a matching `volumeMounts`.",
            "Use `subPath: index.html` to mount a single file instead of a directory.",
            "Without subPath, mounting at a directory replaces its whole contents.",
        ],
    ),
]
