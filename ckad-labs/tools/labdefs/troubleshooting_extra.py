"""Troubleshooting track (part 2): Ingress, Probes, Multi-container, Init,
Jobs, CronJobs, PVC, and general/quota scenarios."""

from __future__ import annotations

from .common import BUSYBOX, NGINX
from .model import Lab, Req, dd, yaml_join

_ING_NOTE = "Requires an Ingress controller; the grading checks the Ingress spec."
_SC_NOTE = "Requires a default StorageClass."


def _svc(ns: str, name: str, port: int = 80) -> str:
    return yaml_join(
        f"""
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: {name}
          namespace: {ns}
        spec:
          replicas: 1
          selector:
            matchLabels:
              app: {name}
          template:
            metadata:
              labels:
                app: {name}
            spec:
              containers:
              - name: web
                image: {NGINX}
                ports:
                - containerPort: 80
        """,
        f"""
        apiVersion: v1
        kind: Service
        metadata:
          name: {name}
          namespace: {ns}
        spec:
          selector:
            app: {name}
          ports:
          - port: {port}
            targetPort: 80
        """,
    )


LABS = [
    # ----------------------------------------------------------- Ingress (3)
    Lab(
        track="troubleshooting",
        slug="ts-17-ing-wrong-backend",
        topic_label="Ingress / backend",
        title="TS-17: Ingress points at a non-existent backend Service",
        namespace="ts-ing-backend",
        est_minutes=11,
        scenario=dd(
            f"""
            {_ING_NOTE}

            Ingress `web` routes host `web.local` to Service `web-missing`,
            which does not exist. The real Service is `web` on port 80. Fix the
            backend service name.
            """
        ),
        setup_yaml=yaml_join(
            _svc("ts-ing-backend", "web"),
            """
            apiVersion: networking.k8s.io/v1
            kind: Ingress
            metadata:
              name: web
              namespace: ts-ing-backend
            spec:
              rules:
              - host: web.local
                http:
                  paths:
                  - path: /
                    pathType: Prefix
                    backend:
                      service:
                        name: web-missing
                        port:
                          number: 80
            """,
        ),
        requirements=[
            Req("Ingress backend service name is web",
                "field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.name}' 'web'"),
            Req("Service `web` has at least one endpoint", "endpoints_present web"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: networking.k8s.io/v1
            kind: Ingress
            metadata:
              name: web
              namespace: ts-ing-backend
            spec:
              rules:
              - host: web.local
                http:
                  paths:
                  - path: /
                    pathType: Prefix
                    backend:
                      service:
                        name: web
                        port:
                          number: 80
            """
        ),
        solution_notes="Point the backend at the real Service name `web`.",
        hints=[
            "`kubectl -n ts-ing-backend describe ingress web` shows the backend.",
            "`kubectl get svc` lists the real Service name.",
            "Edit backend.service.name to `web`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-18-ing-wrong-port",
        topic_label="Ingress / port",
        title="TS-18: Ingress backend uses the wrong Service port",
        namespace="ts-ing-port",
        est_minutes=10,
        scenario=dd(
            f"""
            {_ING_NOTE}

            Ingress `web` targets Service `web` on port `8080`, but the Service
            listens on `80`. Fix the backend port number to `80`.
            """
        ),
        setup_yaml=yaml_join(
            _svc("ts-ing-port", "web"),
            """
            apiVersion: networking.k8s.io/v1
            kind: Ingress
            metadata:
              name: web
              namespace: ts-ing-port
            spec:
              rules:
              - host: web.local
                http:
                  paths:
                  - path: /
                    pathType: Prefix
                    backend:
                      service:
                        name: web
                        port:
                          number: 8080
            """,
        ),
        requirements=[
            Req("Ingress backend port is 80",
                "field_eq ingress web '{.spec.rules[0].http.paths[0].backend.service.port.number}' '80'"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: networking.k8s.io/v1
            kind: Ingress
            metadata:
              name: web
              namespace: ts-ing-port
            spec:
              rules:
              - host: web.local
                http:
                  paths:
                  - path: /
                    pathType: Prefix
                    backend:
                      service:
                        name: web
                        port:
                          number: 80
            """
        ),
        solution_notes="Backend port must match the Service port (80).",
        hints=[
            "Compare the Ingress backend port to `kubectl get svc web`.",
            "The Service port is 80, not 8080.",
            "Set backend.service.port.number to 80.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-19-ing-pathtype",
        topic_label="Ingress / path",
        title="TS-19: Ingress has an invalid path/pathType",
        namespace="ts-ing-path",
        est_minutes=10,
        scenario=dd(
            f"""
            {_ING_NOTE}

            Ingress `web` was created with a path that does not start with `/`
            and is missing `pathType`. Set path `/` and `pathType: Prefix`.
            """
        ),
        setup_commands=[
            "kubectl apply -f - <<'CKAD_BROKEN' || true",
            "apiVersion: networking.k8s.io/v1",
            "kind: Ingress",
            "metadata:",
            "  name: web",
            "  namespace: ts-ing-path",
            "spec:",
            "  rules:",
            "  - host: web.local",
            "    http:",
            "      paths:",
            "      - path: app",
            "        pathType: Prefix",
            "        backend:",
            "          service:",
            "            name: web",
            "            port:",
            "              number: 80",
            "CKAD_BROKEN",
        ],
        setup_yaml=_svc("ts-ing-path", "web"),
        requirements=[
            Req("Ingress path is / with pathType Prefix",
                dd(
                    """
                    field_eq ingress web '{.spec.rules[0].http.paths[0].path}' '/' \\
                      && field_eq ingress web '{.spec.rules[0].http.paths[0].pathType}' 'Prefix'
                    """
                )),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: networking.k8s.io/v1
            kind: Ingress
            metadata:
              name: web
              namespace: ts-ing-path
            spec:
              rules:
              - host: web.local
                http:
                  paths:
                  - path: /
                    pathType: Prefix
                    backend:
                      service:
                        name: web
                        port:
                          number: 80
            """
        ),
        solution_notes="HTTP paths must begin with '/'.",
        hints=[
            "Applying a path without a leading '/' is rejected.",
            "Set `path: /` and `pathType: Prefix`.",
            "Re-apply the corrected Ingress.",
        ],
    ),
    # ------------------------------------------------------------- Probes (4)
    Lab(
        track="troubleshooting",
        slug="ts-20-probe-aggressive-liveness",
        topic_label="Probes / liveness",
        title="TS-20: Liveness probe too aggressive (restarts)",
        namespace="ts-probe-liveness",
        est_minutes=12,
        scenario=dd(
            """
            Deployment `web` keeps restarting: the liveness probe hits a 404
            path with no initial delay and a 1s period. Point it at `/` and use
            sane timings (initialDelaySeconds >= 5, periodSeconds >= 10) so the
            Pods are stable with 0 restarts.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-probe-liveness
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    ports:
                    - containerPort: 80
                    livenessProbe:
                      httpGet:
                        path: /nope
                        port: 80
                      initialDelaySeconds: 0
                      periodSeconds: 1
                      failureThreshold: 1
            """
        ),
        requirements=[
            Req("Liveness path is /",
                "field_eq deployment web '{.spec.template.spec.containers[0].livenessProbe.httpGet.path}' '/'"),
            Req("Deployment `web` is available", "deploy_available web"),
            Req("`web` Pods have 0 restarts", "restarts_zero 'app=web'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-probe-liveness
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    ports:
                    - containerPort: 80
                    livenessProbe:
                      httpGet:
                        path: /
                        port: 80
                      initialDelaySeconds: 5
                      periodSeconds: 10
                      failureThreshold: 3
            """
        ),
        solution_notes="Probe a served path and relax delays/thresholds.",
        hints=[
            "`kubectl -n ts-probe-liveness describe pod -l app=web` -> Liveness 404.",
            "The path /nope returns 404, killing the container.",
            "Use path `/`, initialDelaySeconds 5, periodSeconds 10.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-21-probe-readiness-path",
        topic_label="Probes / readiness",
        title="TS-21: Readiness probe wrong path keeps Pod out of Service",
        namespace="ts-probe-readiness",
        est_minutes=11,
        scenario=dd(
            """
            Service `web` has no endpoints because the Deployment's readiness
            probe targets `/healthz` (404), so Pods never become Ready. Point
            readiness at `/` so the Pods are Ready and the Service gets
            endpoints.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-probe-readiness
            spec:
              replicas: 2
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    ports:
                    - containerPort: 80
                    readinessProbe:
                      httpGet:
                        path: /healthz
                        port: 80
                      periodSeconds: 5
            """,
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web
              namespace: ts-probe-readiness
            spec:
              selector:
                app: web
              ports:
              - port: 80
                targetPort: 80
            """,
        ),
        requirements=[
            Req("Readiness path is /",
                "field_eq deployment web '{.spec.template.spec.containers[0].readinessProbe.httpGet.path}' '/'"),
            Req("Service `web` has at least one endpoint", "endpoints_present web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-probe-readiness
            spec:
              replicas: 2
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    ports:
                    - containerPort: 80
                    readinessProbe:
                      httpGet:
                        path: /
                        port: 80
                      periodSeconds: 5
            """
        ),
        solution_notes="Readiness must pass for Pods to join Service endpoints.",
        hints=[
            "Empty endpoints + Pods not Ready points at readiness.",
            "`/healthz` returns 404 on nginx.",
            "Set readiness path to `/`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-22-probe-startup-short",
        topic_label="Probes / startup",
        title="TS-22: Startup probe budget too short",
        namespace="ts-probe-startup",
        est_minutes=12,
        scenario=dd(
            f"""
            Pod `slow` (takes ~12s to start) is being killed before it is ready:
            its startup probe has `failureThreshold: 1`, `periodSeconds: 1`.
            Increase the startup budget (e.g. failureThreshold 20,
            periodSeconds 2) so the Pod stabilises with 0 restarts.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: slow
              namespace: ts-probe-startup
              labels:
                app: slow
            spec:
              containers:
              - name: slow
                image: {BUSYBOX}
                command: ["sh","-c","sleep 12 && touch /tmp/up && sleep 3600"]
                startupProbe:
                  exec:
                    command: ["test","-f","/tmp/up"]
                  failureThreshold: 1
                  periodSeconds: 1
                livenessProbe:
                  exec:
                    command: ["test","-f","/tmp/up"]
                  periodSeconds: 10
            """
        ),
        requirements=[
            Req("Startup failureThreshold is at least 10",
                "field_gte pod slow '{.spec.containers[0].startupProbe.failureThreshold}' 10"),
            Req("Pod `slow` Running with 0 restarts",
                "pod_running slow && restarts_zero 'app=slow'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: slow
              namespace: ts-probe-startup
              labels:
                app: slow
            spec:
              containers:
              - name: slow
                image: {BUSYBOX}
                command: ["sh","-c","sleep 12 && touch /tmp/up && sleep 3600"]
                startupProbe:
                  exec:
                    command: ["test","-f","/tmp/up"]
                  failureThreshold: 20
                  periodSeconds: 2
                livenessProbe:
                  exec:
                    command: ["test","-f","/tmp/up"]
                  periodSeconds: 10
            """
        ),
        solution_notes="Startup budget must exceed the ~12s start time.",
        hints=[
            "Startup budget = failureThreshold * periodSeconds (here 1s).",
            "The app needs ~12s; the probe kills it at 1s.",
            "Raise failureThreshold to 20 and periodSeconds to 2 (40s budget). Recreate the Pod.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-23-probe-wrong-port",
        topic_label="Probes / port",
        title="TS-23: Liveness probe uses the wrong port",
        namespace="ts-probe-port",
        est_minutes=10,
        scenario=dd(
            """
            Deployment `web` restarts because its liveness probe targets port
            `8080`, but the container serves `80`. Fix the probe port to `80`.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-probe-port
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    ports:
                    - containerPort: 80
                    livenessProbe:
                      httpGet:
                        path: /
                        port: 8080
                      initialDelaySeconds: 5
                      periodSeconds: 10
            """
        ),
        requirements=[
            Req("Liveness probe port is 80",
                "field_eq deployment web '{.spec.template.spec.containers[0].livenessProbe.httpGet.port}' '80'"),
            Req("Deployment `web` is available", "deploy_available web"),
            Req("`web` Pods have 0 restarts", "restarts_zero 'app=web'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-probe-port
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    ports:
                    - containerPort: 80
                    livenessProbe:
                      httpGet:
                        path: /
                        port: 80
                      initialDelaySeconds: 5
                      periodSeconds: 10
            """
        ),
        solution_notes="Probe the port the container actually serves (80).",
        hints=[
            "describe shows 'connection refused' on 8080.",
            "nginx serves on 80.",
            "Set livenessProbe.httpGet.port to 80.",
        ],
    ),
    # -------------------------------------------------- Multi-container (3)
    Lab(
        track="troubleshooting",
        slug="ts-24-multi-volume-path",
        topic_label="Multi-container / volume",
        title="TS-24: Sidecar reads the wrong shared path",
        namespace="ts-multi-path",
        est_minutes=11,
        scenario=dd(
            """
            Pod `pair` has a `writer` that writes `/data/msg` and a `reader`
            that should read it, but the reader mounts the shared volume at
            `/wrong`. Mount it at `/data` in the reader so both share the
            directory and the Pod is Ready (2/2). You may recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: pair
              namespace: ts-multi-path
              labels:
                app: pair
            spec:
              containers:
              - name: writer
                image: {BUSYBOX}
                command: ["sh","-c","echo hi > /data/msg; sleep 3600"]
                volumeMounts:
                - name: shared
                  mountPath: /data
              - name: reader
                image: {BUSYBOX}
                command: ["sh","-c","until cat /data/msg; do sleep 2; done; sleep 3600"]
                volumeMounts:
                - name: shared
                  mountPath: /wrong
              volumes:
              - name: shared
                emptyDir: {{}}
            """
        ),
        requirements=[
            Req("reader mounts shared at /data",
                "field_eq pod pair '{.spec.containers[?(@.name==\"reader\")].volumeMounts[0].mountPath}' '/data'"),
            Req("Pod `pair` is Ready (2/2)", "containers_ready pair 2"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: pair
              namespace: ts-multi-path
              labels:
                app: pair
            spec:
              containers:
              - name: writer
                image: {BUSYBOX}
                command: ["sh","-c","echo hi > /data/msg; sleep 3600"]
                volumeMounts:
                - name: shared
                  mountPath: /data
              - name: reader
                image: {BUSYBOX}
                command: ["sh","-c","until cat /data/msg; do sleep 2; done; sleep 3600"]
                volumeMounts:
                - name: shared
                  mountPath: /data
              volumes:
              - name: shared
                emptyDir: {{}}
            """
        ),
        solution_notes="Both containers must mount the shared volume at /data.",
        hints=[
            "`kubectl -n ts-multi-path logs pair -c reader` loops waiting for the file.",
            "The reader mounts at /wrong, not /data.",
            "Recreate the Pod with the reader mounting at /data.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-25-multi-volume-name",
        topic_label="Multi-container / volume name",
        title="TS-25: volumeMount references an undefined volume",
        namespace="ts-multi-name",
        est_minutes=10,
        scenario=dd(
            """
            Pod `app` will not create: a container mounts volume `data` but the
            Pod defines a volume named `data-vol`. Make the names match so the
            Pod runs. You may recreate the Pod.
            """
        ),
        setup_commands=[
            "kubectl apply -f - <<'CKAD_BROKEN' || true",
            "apiVersion: v1",
            "kind: Pod",
            "metadata:",
            "  name: app",
            "  namespace: ts-multi-name",
            "  labels:",
            "    app: app",
            "spec:",
            "  containers:",
            "  - name: app",
            f"    image: {BUSYBOX}",
            '    command: ["sh","-c","sleep 3600"]',
            "    volumeMounts:",
            "    - name: data",
            "      mountPath: /data",
            "  volumes:",
            "  - name: data-vol",
            "    emptyDir: {}",
            "CKAD_BROKEN",
        ],
        requirements=[
            Req("volumeMount and volume names match (data)",
                dd(
                    """
                    field_eq pod app '{.spec.containers[0].volumeMounts[0].name}' 'data' \\
                      && field_eq pod app '{.spec.volumes[0].name}' 'data'
                    """
                )),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-multi-name
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","sleep 3600"]
                volumeMounts:
                - name: data
                  mountPath: /data
              volumes:
              - name: data
                emptyDir: {{}}
            """
        ),
        solution_notes="A volumeMount.name must match a volumes[].name.",
        hints=[
            "Creating the Pod fails validation: volume 'data' not found.",
            "The volume is named `data-vol` but the mount references `data`.",
            "Rename so both are `data`, then recreate the Pod.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-26-multi-dup-name",
        topic_label="Multi-container / names",
        title="TS-26: Duplicate container names",
        namespace="ts-multi-dup",
        est_minutes=10,
        scenario=dd(
            f"""
            Pod `app` is rejected because both containers are named `app`.
            Rename the second container to `sidecar` so the Pod is created and
            Ready (2/2). You may recreate the Pod.
            """
        ),
        setup_commands=[
            "kubectl apply -f - <<'CKAD_BROKEN' || true",
            "apiVersion: v1",
            "kind: Pod",
            "metadata:",
            "  name: app",
            "  namespace: ts-multi-dup",
            "  labels:",
            "    app: app",
            "spec:",
            "  containers:",
            "  - name: app",
            f"    image: {BUSYBOX}",
            '    command: ["sh","-c","sleep 3600"]',
            "  - name: app",
            f"    image: {BUSYBOX}",
            '    command: ["sh","-c","sleep 3600"]',
            "CKAD_BROKEN",
        ],
        requirements=[
            Req("Pod has containers named app and sidecar",
                dd(
                    """
                    field_contains pod app '{.spec.containers[*].name}' 'app' \\
                      && field_contains pod app '{.spec.containers[*].name}' 'sidecar'
                    """
                )),
            Req("Pod `app` is Ready (2/2)", "containers_ready app 2"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-multi-dup
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","sleep 3600"]
              - name: sidecar
                image: {BUSYBOX}
                command: ["sh","-c","sleep 3600"]
            """
        ),
        solution_notes="Container names must be unique within a Pod.",
        hints=[
            "Applying the Pod fails: duplicate container name 'app'.",
            "Give each container a unique name.",
            "Rename the second to `sidecar`, then recreate the Pod.",
        ],
    ),
    # ------------------------------------------------------ Init containers (3)
    Lab(
        track="troubleshooting",
        slug="ts-27-init-never-completes",
        topic_label="Init / completion",
        title="TS-27: Pod stuck in Init (init never completes)",
        namespace="ts-init-stuck",
        est_minutes=11,
        scenario=dd(
            """
            Pod `app` is stuck `Init:0/1`: the init container's command fails
            forever. Fix the init command so it completes (exit 0) and the Pod
            becomes Ready. You may recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-init-stuck
              labels:
                app: app
            spec:
              initContainers:
              - name: init
                image: {BUSYBOX}
                command: ["sh","-c","exit 1"]
              containers:
              - name: app
                image: {NGINX}
                ports:
                - containerPort: 80
            """
        ),
        requirements=[
            Req("Init container completed (exit 0)", "init_completed app"),
            Req("Pod `app` is Ready", "pod_ready app"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-init-stuck
              labels:
                app: app
            spec:
              initContainers:
              - name: init
                image: {BUSYBOX}
                command: ["sh","-c","echo init ok"]
              containers:
              - name: app
                image: {NGINX}
                ports:
                - containerPort: 80
            """
        ),
        solution_notes="Init must exit 0 before app containers start.",
        hints=[
            "`kubectl -n ts-init-stuck logs app -c init` shows the failure.",
            "`exit 1` never lets the Pod progress past Init.",
            "Make the init command succeed, then recreate the Pod.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-28-init-wrong-volume",
        topic_label="Init / volume",
        title="TS-28: Init writes to a path the app can't see",
        namespace="ts-init-volume",
        est_minutes=12,
        scenario=dd(
            """
            The init container seeds `/work/index.html`, but it mounts the
            shared volume at `/data` while the main container reads `/work`.
            The main container crashes. Fix the init container's mountPath to
            `/work`. You may recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: ts-init-volume
              labels:
                app: web
            spec:
              initContainers:
              - name: seed
                image: {BUSYBOX}
                command: ["sh","-c","echo hi > /work/index.html"]
                volumeMounts:
                - name: content
                  mountPath: /data
              containers:
              - name: web
                image: {BUSYBOX}
                command: ["sh","-c","cat /work/index.html && sleep 3600"]
                volumeMounts:
                - name: content
                  mountPath: /work
              volumes:
              - name: content
                emptyDir: {{}}
            """
        ),
        requirements=[
            Req("Init container mounts content at /work",
                "field_eq pod web '{.spec.initContainers[0].volumeMounts[0].mountPath}' '/work'"),
            Req("Pod `web` is Running", "pod_running web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: ts-init-volume
              labels:
                app: web
            spec:
              initContainers:
              - name: seed
                image: {BUSYBOX}
                command: ["sh","-c","echo hi > /work/index.html"]
                volumeMounts:
                - name: content
                  mountPath: /work
              containers:
              - name: web
                image: {BUSYBOX}
                command: ["sh","-c","cat /work/index.html && sleep 3600"]
                volumeMounts:
                - name: content
                  mountPath: /work
              volumes:
              - name: content
                emptyDir: {{}}
            """
        ),
        solution_notes="Init and main must share the same mountPath (/work).",
        hints=[
            "The init writes /work/index.html but mounts the volume at /data.",
            "So the file lands outside the shared volume.",
            "Mount the init volume at /work, then recreate the Pod.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-29-init-bad-image",
        topic_label="Init / image",
        title="TS-29: Init container image cannot be pulled",
        namespace="ts-init-image",
        est_minutes=10,
        scenario=dd(
            f"""
            Pod `app` is stuck at `Init:ImagePullBackOff` - the init container
            uses a non-existent image tag. Fix it to `{BUSYBOX}`. You may
            recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-init-image
              labels:
                app: app
            spec:
              initContainers:
              - name: init
                image: busybox:nope-not-real
                command: ["sh","-c","echo ok"]
              containers:
              - name: app
                image: {NGINX}
                ports:
                - containerPort: 80
            """
        ),
        requirements=[
            Req("Init container uses a valid image",
                f"field_eq pod app '{{.spec.initContainers[0].image}}' '{BUSYBOX}'"),
            Req("Init completed and Pod Ready", "init_completed app && pod_ready app"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-init-image
              labels:
                app: app
            spec:
              initContainers:
              - name: init
                image: {BUSYBOX}
                command: ["sh","-c","echo ok"]
              containers:
              - name: app
                image: {NGINX}
                ports:
                - containerPort: 80
            """
        ),
        solution_notes="Use a real init image tag (busybox:1.36).",
        hints=[
            "describe shows Init:ImagePullBackOff.",
            "The init image tag does not exist.",
            "Recreate the Pod with init image busybox:1.36.",
        ],
    ),
    # --------------------------------------------------------------- Jobs (3)
    Lab(
        track="troubleshooting",
        slug="ts-30-job-failing-command",
        topic_label="Jobs / command",
        title="TS-30: Job never completes (command fails)",
        namespace="ts-job-fail",
        est_minutes=11,
        scenario=dd(
            """
            Job `migrate` exhausts its retries and never completes - the
            command exits non-zero. Fix the command to succeed (exit 0). Jobs
            are largely immutable, so delete and recreate `migrate`.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: Job
            metadata:
              name: migrate
              namespace: ts-job-fail
            spec:
              backoffLimit: 1
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: migrate
                    image: {BUSYBOX}
                    command: ["sh","-c","exit 1"]
            """
        ),
        requirements=[
            Req("Job `migrate` reaches Complete", "job_complete migrate"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: Job
            metadata:
              name: migrate
              namespace: ts-job-fail
            spec:
              backoffLimit: 1
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: migrate
                    image: {BUSYBOX}
                    command: ["sh","-c","echo migrated; exit 0"]
            """
        ),
        solution_notes="Replace exit 1 with a successful command; recreate the Job.",
        hints=[
            "`kubectl -n ts-job-fail logs job/migrate` shows the failure.",
            "`exit 1` fails every attempt.",
            "Delete the Job and re-apply with a command that exits 0.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-31-job-restartpolicy",
        topic_label="Jobs / restartPolicy",
        title="TS-31: Job rejected (invalid restartPolicy)",
        namespace="ts-job-restart",
        est_minutes=10,
        scenario=dd(
            """
            Job `once` failed to apply because its pod template uses
            `restartPolicy: Always`, which Jobs forbid. Set it to `Never` (or
            `OnFailure`) so the Job runs to Complete.
            """
        ),
        setup_commands=[
            "kubectl apply -f - <<'CKAD_BROKEN' || true",
            "apiVersion: batch/v1",
            "kind: Job",
            "metadata:",
            "  name: once",
            "  namespace: ts-job-restart",
            "spec:",
            "  template:",
            "    spec:",
            "      restartPolicy: Always",
            "      containers:",
            "      - name: once",
            f"        image: {BUSYBOX}",
            '        command: ["sh","-c","echo done"]',
            "CKAD_BROKEN",
        ],
        requirements=[
            Req("Job pod template restartPolicy is Never or OnFailure",
                dd(
                    """
                    rp="$(jp job once '{.spec.template.spec.restartPolicy}')"
                    [ "$rp" = "Never" ] || [ "$rp" = "OnFailure" ]
                    """
                )),
            Req("Job `once` reaches Complete", "job_complete once"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: Job
            metadata:
              name: once
              namespace: ts-job-restart
            spec:
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: once
                    image: {BUSYBOX}
                    command: ["sh","-c","echo done"]
            """
        ),
        solution_notes="Jobs only allow Never or OnFailure.",
        hints=[
            "Applying the Job is rejected: unsupported restartPolicy Always.",
            "Jobs require Never or OnFailure.",
            "Apply the corrected Job.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-32-job-stuck-running",
        topic_label="Jobs / completion",
        title="TS-32: Job never finishes (long-running command)",
        namespace="ts-job-running",
        est_minutes=11,
        scenario=dd(
            """
            Job `batch` (completions 2) never reaches Complete: its command
            sleeps forever instead of exiting. Make the command finish so all
            completions succeed. Delete and recreate the Job.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: Job
            metadata:
              name: batch
              namespace: ts-job-running
            spec:
              completions: 2
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: batch
                    image: {BUSYBOX}
                    command: ["sh","-c","sleep 3600"]
            """
        ),
        requirements=[
            Req("Job `batch` reaches Complete", "job_complete batch"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: Job
            metadata:
              name: batch
              namespace: ts-job-running
            spec:
              completions: 2
              template:
                spec:
                  restartPolicy: Never
                  containers:
                  - name: batch
                    image: {BUSYBOX}
                    command: ["sh","-c","echo work done"]
            """
        ),
        solution_notes="The container must exit 0 for a completion to count.",
        hints=[
            "`kubectl -n ts-job-running get job batch` shows 0 completions.",
            "`sleep 3600` never exits, so the Job can't complete.",
            "Recreate with a command that finishes quickly.",
        ],
    ),
    # ----------------------------------------------------------- CronJobs (3)
    Lab(
        track="troubleshooting",
        slug="ts-33-cron-bad-schedule",
        topic_label="CronJobs / schedule",
        title="TS-33: CronJob has an invalid schedule",
        namespace="ts-cron-schedule",
        est_minutes=10,
        scenario=dd(
            """
            CronJob `report` never fires: its schedule `*/5 * * *` has only 4
            fields. Fix it to the valid 5-field expression `*/5 * * * *`.
            """
        ),
        setup_commands=[
            "kubectl apply -f - <<'CKAD_BROKEN' || true",
            "apiVersion: batch/v1",
            "kind: CronJob",
            "metadata:",
            "  name: report",
            "  namespace: ts-cron-schedule",
            "spec:",
            '  schedule: "*/5 * * *"',
            "  jobTemplate:",
            "    spec:",
            "      template:",
            "        spec:",
            "          restartPolicy: OnFailure",
            "          containers:",
            "          - name: report",
            f"            image: {BUSYBOX}",
            '            command: ["sh","-c","echo report"]',
            "CKAD_BROKEN",
        ],
        requirements=[
            Req("CronJob `report` schedule is */5 * * * *",
                "field_eq cronjob report '{.spec.schedule}' '*/5 * * * *'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: CronJob
            metadata:
              name: report
              namespace: ts-cron-schedule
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
        solution_notes="A cron schedule needs exactly 5 fields.",
        hints=[
            "A valid cron expression has 5 space-separated fields.",
            "`*/5 * * *` is missing one field.",
            "Use `*/5 * * * *`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-34-cron-suspended",
        topic_label="CronJobs / suspend",
        title="TS-34: CronJob is suspended",
        namespace="ts-cron-suspend",
        est_minutes=9,
        scenario=dd(
            """
            CronJob `nightly` never schedules because it is suspended. Set
            `suspend: false` so it can run on its schedule.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: CronJob
            metadata:
              name: nightly
              namespace: ts-cron-suspend
            spec:
              schedule: "*/5 * * * *"
              suspend: true
              jobTemplate:
                spec:
                  template:
                    spec:
                      restartPolicy: OnFailure
                      containers:
                      - name: nightly
                        image: {BUSYBOX}
                        command: ["sh","-c","echo nightly"]
            """
        ),
        requirements=[
            Req("CronJob `nightly` is not suspended",
                "field_eq cronjob nightly '{.spec.suspend}' 'false'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: CronJob
            metadata:
              name: nightly
              namespace: ts-cron-suspend
            spec:
              schedule: "*/5 * * * *"
              suspend: false
              jobTemplate:
                spec:
                  template:
                    spec:
                      restartPolicy: OnFailure
                      containers:
                      - name: nightly
                        image: {BUSYBOX}
                        command: ["sh","-c","echo nightly"]
            """
        ),
        solution_notes="suspend: true blocks scheduling.",
        hints=[
            "`kubectl -n ts-cron-suspend get cronjob nightly` shows SUSPEND True.",
            "`kubectl patch cronjob nightly -p '{\"spec\":{\"suspend\":false}}'`.",
            "Or edit and set suspend: false.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-35-cron-bad-restartpolicy",
        topic_label="CronJobs / template",
        title="TS-35: CronJob jobTemplate has invalid restartPolicy",
        namespace="ts-cron-restart",
        est_minutes=10,
        scenario=dd(
            """
            CronJob `cleanup` was rejected: its jobTemplate pod uses
            `restartPolicy: Always`, which batch workloads forbid. Set it to
            `OnFailure`.
            """
        ),
        setup_commands=[
            "kubectl apply -f - <<'CKAD_BROKEN' || true",
            "apiVersion: batch/v1",
            "kind: CronJob",
            "metadata:",
            "  name: cleanup",
            "  namespace: ts-cron-restart",
            "spec:",
            '  schedule: "0 * * * *"',
            "  jobTemplate:",
            "    spec:",
            "      template:",
            "        spec:",
            "          restartPolicy: Always",
            "          containers:",
            "          - name: cleanup",
            f"            image: {BUSYBOX}",
            '            command: ["sh","-c","echo cleanup"]',
            "CKAD_BROKEN",
        ],
        requirements=[
            Req("jobTemplate restartPolicy is OnFailure or Never",
                dd(
                    """
                    rp="$(jp cronjob cleanup '{.spec.jobTemplate.spec.template.spec.restartPolicy}')"
                    [ "$rp" = "OnFailure" ] || [ "$rp" = "Never" ]
                    """
                )),
            Req("CronJob `cleanup` exists", "cronjob_exists cleanup"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: batch/v1
            kind: CronJob
            metadata:
              name: cleanup
              namespace: ts-cron-restart
            spec:
              schedule: "0 * * * *"
              jobTemplate:
                spec:
                  template:
                    spec:
                      restartPolicy: OnFailure
                      containers:
                      - name: cleanup
                        image: {BUSYBOX}
                        command: ["sh","-c","echo cleanup"]
            """
        ),
        solution_notes="Job pods must use OnFailure or Never.",
        hints=[
            "Applying the CronJob is rejected due to restartPolicy Always.",
            "Batch pods only allow OnFailure or Never.",
            "Apply the corrected CronJob.",
        ],
    ),
    # ---------------------------------------------------------------- PVC (3)
    Lab(
        track="troubleshooting",
        slug="ts-36-pvc-wrong-claim",
        topic_label="PVC / claim",
        title="TS-36: Pod references the wrong PVC name",
        namespace="ts-pvc-claim",
        est_minutes=11,
        scenario=dd(
            f"""
            {_SC_NOTE}

            Pod `writer` is `Pending`: it mounts PVC `data`, but the real claim
            is `app-data`. Fix the Pod's claimName to `app-data`. You may
            recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: app-data
              namespace: ts-pvc-claim
            spec:
              accessModes:
              - ReadWriteOnce
              resources:
                requests:
                  storage: 128Mi
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: writer
              namespace: ts-pvc-claim
              labels:
                app: writer
            spec:
              containers:
              - name: writer
                image: {BUSYBOX}
                command: ["sh","-c","echo hi > /srv/x; sleep 3600"]
                volumeMounts:
                - name: data
                  mountPath: /srv
              volumes:
              - name: data
                persistentVolumeClaim:
                  claimName: data
            """
        ),
        requirements=[
            Req("Pod references PVC app-data",
                "field_eq pod writer '{.spec.volumes[0].persistentVolumeClaim.claimName}' 'app-data'"),
            Req("Pod `writer` is Running", "pod_running writer"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: app-data
              namespace: ts-pvc-claim
            spec:
              accessModes:
              - ReadWriteOnce
              resources:
                requests:
                  storage: 128Mi
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: writer
              namespace: ts-pvc-claim
              labels:
                app: writer
            spec:
              containers:
              - name: writer
                image: {BUSYBOX}
                command: ["sh","-c","echo hi > /srv/x; sleep 3600"]
                volumeMounts:
                - name: data
                  mountPath: /srv
              volumes:
              - name: data
                persistentVolumeClaim:
                  claimName: app-data
            """
        ),
        solution_notes="claimName must match an existing PVC (app-data).",
        hints=[
            "`kubectl -n ts-pvc-claim describe pod writer` -> persistentvolumeclaim not found.",
            "`kubectl get pvc` shows the real claim name.",
            "Recreate the Pod with claimName app-data.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-37-pvc-bad-storageclass",
        topic_label="PVC / storageClass",
        title="TS-37: PVC stays Pending (bad storageClassName)",
        namespace="ts-pvc-sc",
        est_minutes=12,
        scenario=dd(
            f"""
            {_SC_NOTE}

            PVC `data` is stuck `Pending` because it requests a non-existent
            StorageClass `fast-nope`. Recreate the PVC without a
            `storageClassName` (so it uses the default) and request `128Mi`
            ReadWriteOnce. It must become `Bound`.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: data
              namespace: ts-pvc-sc
            spec:
              storageClassName: fast-nope
              accessModes:
              - ReadWriteOnce
              resources:
                requests:
                  storage: 128Mi
            """
        ),
        requirements=[
            Req("PVC `data` is Bound", "pvc_bound data"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: data
              namespace: ts-pvc-sc
            spec:
              accessModes:
              - ReadWriteOnce
              resources:
                requests:
                  storage: 128Mi
            """
        ),
        solution_notes="Drop the bogus storageClassName so the default provisions it.",
        hints=[
            "`kubectl -n ts-pvc-sc describe pvc data` -> storageclass not found.",
            "StorageClass `fast-nope` does not exist.",
            "PVC spec is immutable - delete and recreate without storageClassName.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-38-pvc-deploy-claim",
        topic_label="PVC / deployment",
        title="TS-38: Deployment references a missing PVC",
        namespace="ts-pvc-deploy",
        est_minutes=11,
        scenario=dd(
            f"""
            {_SC_NOTE}

            Deployment `keeper` Pods are `Pending`: the template mounts PVC
            `state-pvc`, but the claim is named `state`. Fix the claimName to
            `state`.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: state
              namespace: ts-pvc-deploy
            spec:
              accessModes:
              - ReadWriteOnce
              resources:
                requests:
                  storage: 128Mi
            """,
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: keeper
              namespace: ts-pvc-deploy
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
                    command: ["sh","-c","echo hi > /data/x; sleep 3600"]
                    volumeMounts:
                    - name: state
                      mountPath: /data
                  volumes:
                  - name: state
                    persistentVolumeClaim:
                      claimName: state-pvc
            """
        ),
        requirements=[
            Req("Deployment references PVC state",
                "field_eq deployment keeper '{.spec.template.spec.volumes[0].persistentVolumeClaim.claimName}' 'state'"),
            Req("Deployment `keeper` is available", "deploy_available keeper"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: PersistentVolumeClaim
            metadata:
              name: state
              namespace: ts-pvc-deploy
            spec:
              accessModes:
              - ReadWriteOnce
              resources:
                requests:
                  storage: 128Mi
            """,
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: keeper
              namespace: ts-pvc-deploy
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
                    command: ["sh","-c","echo hi > /data/x; sleep 3600"]
                    volumeMounts:
                    - name: state
                      mountPath: /data
                  volumes:
                  - name: state
                    persistentVolumeClaim:
                      claimName: state
            """
        ),
        solution_notes="Fix the template claimName to the real PVC (state).",
        hints=[
            "describe the Pending pod -> claim 'state-pvc' not found.",
            "The PVC is named `state`.",
            "Edit the template volume's claimName to `state`.",
        ],
    ),
    # ------------------------------------------------------ General/quota (5)
    Lab(
        track="troubleshooting",
        slug="ts-39-quota-requests",
        topic_label="General / ResourceQuota",
        title="TS-39: Pods rejected - ResourceQuota requires requests",
        namespace="ts-quota-requests",
        est_minutes=13,
        scenario=dd(
            f"""
            A ResourceQuota in `ts-quota-requests` requires every pod to set CPU
            and memory requests. Deployment `web` sets none, so no Pods are
            created. Add requests `cpu=50m, memory=64Mi` to the container so the
            Deployment becomes available.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ResourceQuota
            metadata:
              name: requires-requests
              namespace: ts-quota-requests
            spec:
              hard:
                requests.cpu: "2"
                requests.memory: 1Gi
            """,
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-quota-requests
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        requirements=[
            Req("Container sets cpu=50m and memory=64Mi requests",
                dd(
                    """
                    field_eq deployment web '{.spec.template.spec.containers[0].resources.requests.cpu}' '50m' \\
                      && field_eq deployment web '{.spec.template.spec.containers[0].resources.requests.memory}' '64Mi'
                    """
                )),
            Req("Deployment `web` is available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-quota-requests
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    resources:
                      requests:
                        cpu: 50m
                        memory: 64Mi
            """
        ),
        solution_notes="When a quota sets requests.*, every pod must declare requests.",
        hints=[
            "`kubectl -n ts-quota-requests describe rs` -> 'must specify requests.cpu'.",
            "The ResourceQuota forces requests on all pods.",
            "Add resources.requests to the container template.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-40-limitrange-max",
        topic_label="General / LimitRange",
        title="TS-40: Container exceeds LimitRange maximum",
        namespace="ts-limitrange",
        est_minutes=12,
        scenario=dd(
            f"""
            A LimitRange caps container CPU limits at `200m` in
            `ts-limitrange`. Deployment `web` sets `cpu` limit `2`, so its Pods
            are rejected. Lower the CPU limit to `100m` so the Deployment
            becomes available.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: LimitRange
            metadata:
              name: cpu-cap
              namespace: ts-limitrange
            spec:
              limits:
              - type: Container
                max:
                  cpu: 200m
            """,
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-limitrange
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    resources:
                      limits:
                        cpu: "2"
            """
        ),
        requirements=[
            Req("Container CPU limit is 100m",
                "field_eq deployment web '{.spec.template.spec.containers[0].resources.limits.cpu}' '100m'"),
            Req("Deployment `web` is available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-limitrange
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
                    resources:
                      limits:
                        cpu: 100m
            """
        ),
        solution_notes="Limit must be <= the LimitRange max (200m).",
        hints=[
            "`kubectl -n ts-limitrange describe rs` -> 'maximum cpu usage per Container'.",
            "The LimitRange max cpu is 200m; the Deployment asks for 2.",
            "Set the CPU limit to 100m.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-41-quota-podcount",
        topic_label="General / ResourceQuota",
        title="TS-41: Pod-count quota blocks replicas",
        namespace="ts-quota-pods",
        est_minutes=11,
        scenario=dd(
            """
            A ResourceQuota caps pods at `1` in `ts-quota-pods`, but Deployment
            `web` requests 3 replicas, so only 1 Pod runs. Scale the Deployment
            to `1` replica so it is fully available within the quota.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ResourceQuota
            metadata:
              name: max-pods
              namespace: ts-quota-pods
            spec:
              hard:
                pods: "1"
            """,
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-quota-pods
            spec:
              replicas: 3
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        requirements=[
            Req("Deployment `web` is scaled to 1 replica",
                "field_eq deployment web '{.spec.replicas}' '1'"),
            Req("Deployment `web` is available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-quota-pods
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        solution_notes="Fit within the pod quota by scaling to 1.",
        hints=[
            "`kubectl -n ts-quota-pods describe rs` -> 'exceeded quota: pods'.",
            "The quota allows only 1 pod.",
            "`kubectl -n ts-quota-pods scale deploy/web --replicas=1`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-42-missing-sa",
        topic_label="General / ServiceAccount",
        title="TS-42: Deployment references a missing ServiceAccount",
        namespace="ts-missing-sa",
        est_minutes=11,
        scenario=dd(
            """
            Deployment `web` creates no Pods: its template references
            ServiceAccount `deploy-bot`, which does not exist. Create the
            ServiceAccount `deploy-bot` so the Deployment becomes available.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-missing-sa
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  serviceAccountName: deploy-bot
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        requirements=[
            Req("ServiceAccount `deploy-bot` exists",
                "res_exists serviceaccount deploy-bot"),
            Req("Deployment `web` is available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ServiceAccount
            metadata:
              name: deploy-bot
              namespace: ts-missing-sa
            """
        ),
        solution_notes="Create the referenced ServiceAccount.",
        hints=[
            "`kubectl -n ts-missing-sa describe rs` -> 'error looking up service account'.",
            "The SA `deploy-bot` is missing.",
            "`kubectl -n ts-missing-sa create serviceaccount deploy-bot`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-43-scaled-to-zero",
        topic_label="General / scale",
        title="TS-43: Deployment scaled to zero",
        namespace="ts-scaled-zero",
        est_minutes=10,
        scenario=dd(
            """
            Users report `web` is down. The Deployment exists but was scaled to
            `0` replicas, so there are no Pods. Scale it back up to `2` replicas
            so it is available.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-scaled-zero
            spec:
              replicas: 0
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        requirements=[
            Req("Deployment `web` has 2 replicas",
                "field_eq deployment web '{.spec.replicas}' '2'"),
            Req("Deployment `web` is available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-scaled-zero
            spec:
              replicas: 2
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        solution_notes="Scale the Deployment back up.",
        hints=[
            "`kubectl -n ts-scaled-zero get deploy web` shows 0/0.",
            "Replicas is 0.",
            "`kubectl -n ts-scaled-zero scale deploy/web --replicas=2`.",
        ],
    ),
]
