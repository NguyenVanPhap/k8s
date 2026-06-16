"""Troubleshooting track (part 1): Pod, Deployment, ConfigMap, Secret, Service.

Each lab deploys intentionally broken resources via setup.sh; the candidate
diagnoses and fixes them. solution.yaml holds the corrected manifests.
The remaining troubleshooting labs live in troubleshooting_extra.py.
"""

from __future__ import annotations

from .common import BUSYBOX, NGINX
from .model import Lab, Req, dd, yaml_join
from .troubleshooting_extra import LABS as _EXTRA

_CORE = [
    # ---------------------------------------------------------------- Pod (3)
    Lab(
        track="troubleshooting",
        slug="ts-01-pod-imagepull",
        topic_label="Pod / image",
        title="TS-01: Pod stuck in ImagePullBackOff",
        namespace="ts-pod-imagepull",
        est_minutes=10,
        scenario=dd(
            """
            Pod `web` will not start. Investigate with `kubectl describe pod`
            and `kubectl get events`, then fix the cause so the Pod runs.
            Keep the name `web` and label `app=web`.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: ts-pod-imagepull
              labels:
                app: web
            spec:
              containers:
              - name: web
                image: nginx:1.27-this-tag-does-not-exist
                ports:
                - containerPort: 80
            """
        ),
        requirements=[
            Req("Pod `web` uses a valid pullable image",
                f"field_eq pod web '{{.spec.containers[0].image}}' '{NGINX}'"),
            Req("Pod `web` is Running", "pod_running web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: ts-pod-imagepull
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
        solution_notes="Replace the bogus image tag with a real one (nginx:1.27).",
        hints=[
            "`kubectl -n ts-pod-imagepull describe pod web` shows the pull error.",
            "The image tag does not exist in the registry.",
            "Recreate the Pod with image `nginx:1.27` (delete+apply, Pods are immutable on image edit only via recreate).",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-02-pod-crashloop",
        topic_label="Pod / crashloop",
        title="TS-02: Pod in CrashLoopBackOff",
        namespace="ts-pod-crashloop",
        est_minutes=12,
        scenario=dd(
            """
            Pod `worker` keeps restarting. Use logs and describe to find why,
            then fix the command so the container stays up (it should run a
            long-lived process). Keep name `worker`, label `app=worker`.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: worker
              namespace: ts-pod-crashloop
              labels:
                app: worker
            spec:
              containers:
              - name: worker
                image: {BUSYBOX}
                command: ["sh","-c","exit 1"]
            """
        ),
        requirements=[
            Req("Pod `worker` is Running", "pod_running worker"),
            Req("Pod `worker` has 0 restarts (stable)", "restarts_zero 'app=worker'"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: worker
              namespace: ts-pod-crashloop
              labels:
                app: worker
            spec:
              containers:
              - name: worker
                image: {BUSYBOX}
                command: ["sh","-c","echo started; sleep 3600"]
            """
        ),
        solution_notes="The command exits immediately; make it a long-running process.",
        hints=[
            "`kubectl -n ts-pod-crashloop logs worker --previous` shows the last exit.",
            "`exit 1` ends the container, triggering restart.",
            "Use a command that blocks, e.g. `sleep 3600`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-03-pod-pending-nodeselector",
        topic_label="Pod / scheduling",
        title="TS-03: Pod Pending due to nodeSelector",
        namespace="ts-pod-pending",
        est_minutes=11,
        scenario=dd(
            """
            Pod `app` is stuck `Pending` and never schedules. Find out why
            (`kubectl describe pod` shows scheduling events), then make it
            schedulable. Keep name `app`, label `app=app`. Do not add nodes or
            labels to nodes - fix the Pod spec.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-pod-pending
              labels:
                app: app
            spec:
              nodeSelector:
                disktype: nonexistent-ssd
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","sleep 3600"]
            """
        ),
        requirements=[
            Req("Pod `app` has no impossible nodeSelector",
                "[ -z \"$(jp pod app '{.spec.nodeSelector.disktype}')\" ]"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-pod-pending
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","sleep 3600"]
            """
        ),
        solution_notes="Remove the nodeSelector that matches no node.",
        hints=[
            "`kubectl -n ts-pod-pending describe pod app` -> 'didn't match node selector'.",
            "No node has label `disktype=nonexistent-ssd`.",
            "Delete the Pod and recreate it without that nodeSelector.",
        ],
    ),
    # --------------------------------------------------------- Deployment (4)
    Lab(
        track="troubleshooting",
        slug="ts-04-deploy-selector-mismatch",
        topic_label="Deployment / selector",
        title="TS-04: Deployment selector/template label mismatch",
        namespace="ts-deploy-selector",
        est_minutes=11,
        scenario=dd(
            """
            Deployment `web` does not become ready. The Pod template labels do
            not match `spec.selector.matchLabels`. Align them so the Deployment
            reaches 2 ready replicas. Keep the selector `app=web`.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-deploy-selector
            spec:
              replicas: 2
              selector:
                matchLabels:
                  app: web
              template:
                metadata:
                  labels:
                    app: web-v2
                spec:
                  containers:
                  - name: web
                    image: {NGINX}
            """
        ),
        requirements=[
            Req("Pod template label app=web matches the selector",
                "field_eq deployment web '{.spec.template.metadata.labels.app}' 'web'"),
            Req("Deployment `web` is available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-deploy-selector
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
        solution_notes="Set the template label app=web to match the selector.",
        hints=[
            "Compare `spec.selector.matchLabels` with `spec.template.metadata.labels`.",
            "They must be identical (the selector is immutable).",
            "Edit the template label to `app: web`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-05-deploy-bad-image",
        topic_label="Deployment / rollout",
        title="TS-05: Deployment rollout stuck on a bad image",
        namespace="ts-deploy-image",
        est_minutes=10,
        scenario=dd(
            """
            Deployment `api` is stuck mid-rollout: new Pods cannot pull the
            image. Fix the image so the rollout completes with 3 ready
            replicas. Do not change replicas or labels.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: api
              namespace: ts-deploy-image
            spec:
              replicas: 3
              selector:
                matchLabels:
                  app: api
              template:
                metadata:
                  labels:
                    app: api
                spec:
                  containers:
                  - name: api
                    image: nginx:99.99-broken
            """
        ),
        requirements=[
            Req("Deployment `api` uses a valid image",
                f"field_eq deployment api '{{.spec.template.spec.containers[0].image}}' '{NGINX}'"),
            Req("Deployment `api` is available (3/3)", "deploy_available api"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: api
              namespace: ts-deploy-image
            spec:
              replicas: 3
              selector:
                matchLabels:
                  app: api
              template:
                metadata:
                  labels:
                    app: api
                spec:
                  containers:
                  - name: api
                    image: {NGINX}
            """
        ),
        solution_notes="Set a valid image: kubectl set image deploy/api api=nginx:1.27.",
        hints=[
            "`kubectl -n ts-deploy-image rollout status deploy/api` hangs.",
            "`kubectl get pods` shows ErrImagePull on the new ReplicaSet.",
            "`kubectl -n ts-deploy-image set image deploy/api api=nginx:1.27`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-06-deploy-impossible-resources",
        topic_label="Deployment / resources",
        title="TS-06: Deployment Pods Pending (impossible resource request)",
        namespace="ts-deploy-resources",
        est_minutes=12,
        scenario=dd(
            """
            Deployment `heavy` Pods are `Pending` - they request more memory
            than any node has. Lower the memory request to `64Mi` (keep a
            request set) so the Deployment schedules and becomes available.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: heavy
              namespace: ts-deploy-resources
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: heavy
              template:
                metadata:
                  labels:
                    app: heavy
                spec:
                  containers:
                  - name: heavy
                    image: {NGINX}
                    resources:
                      requests:
                        memory: 9000Gi
            """
        ),
        requirements=[
            Req("Memory request is 64Mi",
                "field_eq deployment heavy '{.spec.template.spec.containers[0].resources.requests.memory}' '64Mi'"),
            Req("Deployment `heavy` is available", "deploy_available heavy"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: heavy
              namespace: ts-deploy-resources
            spec:
              replicas: 1
              selector:
                matchLabels:
                  app: heavy
              template:
                metadata:
                  labels:
                    app: heavy
                spec:
                  containers:
                  - name: heavy
                    image: {NGINX}
                    resources:
                      requests:
                        memory: 64Mi
            """
        ),
        solution_notes="9000Gi cannot be satisfied; set memory request to 64Mi.",
        hints=[
            "`kubectl -n ts-deploy-resources describe pod` -> 'Insufficient memory'.",
            "The request (9000Gi) exceeds node capacity.",
            "Edit `resources.requests.memory` to `64Mi`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-07-deploy-paused-rollout",
        topic_label="Deployment / rollout",
        title="TS-07: Deployment rollout is paused",
        namespace="ts-deploy-paused",
        est_minutes=10,
        scenario=dd(
            """
            Deployment `web` was updated to image nginx:1.27 but the change is
            not rolling out - the rollout is paused. Resume it so the new image
            is live and the Deployment is available. Keep 2 replicas.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-deploy-paused
            spec:
              replicas: 2
              paused: true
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
            Req("Deployment `web` is not paused",
                "[ \"$(jp deployment web '{.spec.paused}')\" != 'true' ]"),
            Req("Deployment `web` is available", "deploy_available web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-deploy-paused
            spec:
              replicas: 2
              paused: false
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
        solution_notes="Resume with: kubectl rollout resume deploy/web.",
        hints=[
            "`kubectl -n ts-deploy-paused rollout status deploy/web` reports paused.",
            "`spec.paused: true` blocks the rollout.",
            "`kubectl -n ts-deploy-paused rollout resume deploy/web`.",
        ],
    ),
    # ---------------------------------------------------------- ConfigMap (3)
    Lab(
        track="troubleshooting",
        slug="ts-08-cm-missing-key",
        topic_label="ConfigMap / key",
        title="TS-08: Pod fails - missing ConfigMap key",
        namespace="ts-cm-missing-key",
        est_minutes=11,
        scenario=dd(
            """
            Pod `app` is in `CreateContainerConfigError`: it references key
            `APP_MODE` from ConfigMap `app-config`, which lacks that key. Add
            `APP_MODE=production` to the ConfigMap (keep existing keys) and get
            the Pod Running. You may recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: app-config
              namespace: ts-cm-missing-key
            data:
              LOG_LEVEL: info
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-cm-missing-key
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","echo $APP_MODE; sleep 3600"]
                env:
                - name: APP_MODE
                  valueFrom:
                    configMapKeyRef:
                      name: app-config
                      key: APP_MODE
            """
        ),
        requirements=[
            Req("ConfigMap has APP_MODE=production",
                "field_eq configmap app-config '{.data.APP_MODE}' 'production'"),
            Req("ConfigMap keeps LOG_LEVEL=info",
                "field_eq configmap app-config '{.data.LOG_LEVEL}' 'info'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: app-config
              namespace: ts-cm-missing-key
            data:
              LOG_LEVEL: info
              APP_MODE: production
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-cm-missing-key
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","echo $APP_MODE; sleep 3600"]
                env:
                - name: APP_MODE
                  valueFrom:
                    configMapKeyRef:
                      name: app-config
                      key: APP_MODE
            """
        ),
        solution_notes="Add APP_MODE to the ConfigMap, then recreate the Pod.",
        hints=[
            "`kubectl -n ts-cm-missing-key describe pod app` -> CreateContainerConfigError.",
            "The referenced key APP_MODE is absent.",
            "Edit the ConfigMap to add it, then delete/recreate the Pod.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-09-cm-wrong-name",
        topic_label="ConfigMap / reference",
        title="TS-09: Pod references the wrong ConfigMap name",
        namespace="ts-cm-wrong-name",
        est_minutes=10,
        scenario=dd(
            """
            Pod `app` references ConfigMap `app-cfg`, but the real ConfigMap is
            named `app-config`. Fix the Pod's reference (do not rename the
            ConfigMap) so the Pod runs. You may recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: app-config
              namespace: ts-cm-wrong-name
            data:
              GREETING: hi
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-cm-wrong-name
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","echo $GREETING; sleep 3600"]
                env:
                - name: GREETING
                  valueFrom:
                    configMapKeyRef:
                      name: app-cfg
                      key: GREETING
            """
        ),
        requirements=[
            Req("Pod references ConfigMap app-config",
                "field_eq pod app '{.spec.containers[0].env[0].valueFrom.configMapKeyRef.name}' 'app-config'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: app-config
              namespace: ts-cm-wrong-name
            data:
              GREETING: hi
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-cm-wrong-name
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","echo $GREETING; sleep 3600"]
                env:
                - name: GREETING
                  valueFrom:
                    configMapKeyRef:
                      name: app-config
                      key: GREETING
            """
        ),
        solution_notes="configMapKeyRef.name should be app-config.",
        hints=[
            "`kubectl -n ts-cm-wrong-name get cm` shows the real name.",
            "The Pod's configMapKeyRef.name is misspelled.",
            "Recreate the Pod pointing at `app-config`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-10-cm-wrong-mountpath",
        topic_label="ConfigMap / volume",
        title="TS-10: ConfigMap volume mounted at the wrong path",
        namespace="ts-cm-mountpath",
        est_minutes=11,
        scenario=dd(
            """
            Pod `web` should serve a file from ConfigMap `web-content` at
            `/usr/share/nginx/html/index.html`, but the volume is mounted at
            `/wrong`. The container command checks the right path and crashes.
            Fix the mountPath (and subPath) so the Pod runs. You may recreate
            the Pod.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: web-content
              namespace: ts-cm-mountpath
            data:
              index.html: "hello"
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: ts-cm-mountpath
              labels:
                app: web
            spec:
              containers:
              - name: web
                image: {BUSYBOX}
                command: ["sh","-c","cat /usr/share/nginx/html/index.html && sleep 3600"]
                volumeMounts:
                - name: content
                  mountPath: /wrong
                  subPath: index.html
              volumes:
              - name: content
                configMap:
                  name: web-content
            """
        ),
        requirements=[
            Req("Volume mounts at /usr/share/nginx/html/index.html",
                "field_eq pod web '{.spec.containers[0].volumeMounts[0].mountPath}' '/usr/share/nginx/html/index.html'"),
            Req("Pod `web` is Running", "pod_running web"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: ConfigMap
            metadata:
              name: web-content
              namespace: ts-cm-mountpath
            data:
              index.html: "hello"
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: web
              namespace: ts-cm-mountpath
              labels:
                app: web
            spec:
              containers:
              - name: web
                image: {BUSYBOX}
                command: ["sh","-c","cat /usr/share/nginx/html/index.html && sleep 3600"]
                volumeMounts:
                - name: content
                  mountPath: /usr/share/nginx/html/index.html
                  subPath: index.html
              volumes:
              - name: content
                configMap:
                  name: web-content
            """
        ),
        solution_notes="Mount the file at the path the container reads.",
        hints=[
            "`kubectl -n ts-cm-mountpath logs web` shows the missing file path.",
            "The mountPath does not match where the command reads.",
            "Set mountPath to `/usr/share/nginx/html/index.html` with subPath index.html.",
        ],
    ),
    # ------------------------------------------------------------- Secret (3)
    Lab(
        track="troubleshooting",
        slug="ts-11-secret-wrong-key",
        topic_label="Secret / key",
        title="TS-11: Pod references a non-existent Secret key",
        namespace="ts-secret-key",
        est_minutes=10,
        scenario=dd(
            """
            Pod `app` injects `DB_PASSWORD` from Secret `db-cred` using key
            `DATABASE_PASSWORD`, but the Secret's key is `DB_PASSWORD`. Fix the
            reference (do not change the Secret) so the Pod runs. You may
            recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Secret
            metadata:
              name: db-cred
              namespace: ts-secret-key
            type: Opaque
            stringData:
              DB_PASSWORD: p@ss
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-secret-key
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
                      key: DATABASE_PASSWORD
            """
        ),
        requirements=[
            Req("secretKeyRef key is DB_PASSWORD",
                "field_eq pod app '{.spec.containers[0].env[0].valueFrom.secretKeyRef.key}' 'DB_PASSWORD'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Secret
            metadata:
              name: db-cred
              namespace: ts-secret-key
            type: Opaque
            stringData:
              DB_PASSWORD: p@ss
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-secret-key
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
        solution_notes="The Secret key is DB_PASSWORD; fix secretKeyRef.key.",
        hints=[
            "`kubectl -n ts-secret-key get secret db-cred -o jsonpath='{.data}'`.",
            "The referenced key name doesn't exist in the Secret.",
            "Recreate the Pod pointing key at `DB_PASSWORD`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-12-secret-missing",
        topic_label="Secret / missing",
        title="TS-12: Pod references a Secret that does not exist",
        namespace="ts-secret-missing",
        est_minutes=11,
        scenario=dd(
            """
            Pod `app` cannot start because it references Secret `api-cred`,
            which was never created. Create the Opaque Secret `api-cred` with
            key `API_KEY=topsecret`, then get the Pod Running. You may recreate
            the Pod.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-secret-missing
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","test -n \\"$API_KEY\\" && sleep 3600"]
                env:
                - name: API_KEY
                  valueFrom:
                    secretKeyRef:
                      name: api-cred
                      key: API_KEY
            """
        ),
        requirements=[
            Req("Secret `api-cred` exists with key API_KEY",
                "field_nonempty secret api-cred '{.data.API_KEY}'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Secret
            metadata:
              name: api-cred
              namespace: ts-secret-missing
            type: Opaque
            stringData:
              API_KEY: topsecret
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-secret-missing
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","test -n \\"$API_KEY\\" && sleep 3600"]
                env:
                - name: API_KEY
                  valueFrom:
                    secretKeyRef:
                      name: api-cred
                      key: API_KEY
            """
        ),
        solution_notes="Create the missing Secret, then recreate the Pod.",
        hints=[
            "`kubectl -n ts-secret-missing describe pod app` -> secret not found.",
            "`kubectl create secret generic api-cred --from-literal=API_KEY=topsecret`.",
            "Then delete/recreate the Pod.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-13-secret-volume-path",
        topic_label="Secret / volume",
        title="TS-13: Secret volume mounted at the wrong path",
        namespace="ts-secret-path",
        est_minutes=11,
        scenario=dd(
            """
            Pod `app` reads `/etc/secret/token` but the Secret volume is
            mounted at `/etc/wrong`, so the container crashes. Fix the
            mountPath to `/etc/secret`. You may recreate the Pod.
            """
        ),
        setup_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Secret
            metadata:
              name: tok
              namespace: ts-secret-path
            type: Opaque
            stringData:
              token: abc
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-secret-path
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","cat /etc/secret/token && sleep 3600"]
                volumeMounts:
                - name: sec
                  mountPath: /etc/wrong
              volumes:
              - name: sec
                secret:
                  secretName: tok
            """
        ),
        requirements=[
            Req("Secret volume mounts at /etc/secret",
                "field_eq pod app '{.spec.containers[0].volumeMounts[0].mountPath}' '/etc/secret'"),
            Req("Pod `app` is Running", "pod_running app"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Secret
            metadata:
              name: tok
              namespace: ts-secret-path
            type: Opaque
            stringData:
              token: abc
            """,
            f"""
            apiVersion: v1
            kind: Pod
            metadata:
              name: app
              namespace: ts-secret-path
              labels:
                app: app
            spec:
              containers:
              - name: app
                image: {BUSYBOX}
                command: ["sh","-c","cat /etc/secret/token && sleep 3600"]
                volumeMounts:
                - name: sec
                  mountPath: /etc/secret
              volumes:
              - name: sec
                secret:
                  secretName: tok
            """
        ),
        solution_notes="Mount the secret volume where the app reads it.",
        hints=[
            "`kubectl -n ts-secret-path logs app` shows the missing file.",
            "The mountPath is /etc/wrong but the app reads /etc/secret.",
            "Recreate the Pod with mountPath `/etc/secret`.",
        ],
    ),
    # ------------------------------------------------------------ Service (3)
    Lab(
        track="troubleshooting",
        slug="ts-14-svc-selector",
        topic_label="Service / selector",
        title="TS-14: Service has no endpoints (selector mismatch)",
        namespace="ts-svc-selector",
        est_minutes=11,
        scenario=dd(
            """
            Service `web` returns no endpoints. The Deployment `web` Pods are
            healthy, but the Service selector does not match their labels. Fix
            the Service selector so it has endpoints. Pods are labelled
            `app=web`.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-svc-selector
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
            """,
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web
              namespace: ts-svc-selector
            spec:
              selector:
                app: web-old
              ports:
              - port: 80
                targetPort: 80
            """
        ),
        requirements=[
            Req("Service `web` selector is app=web",
                "field_eq service web '{.spec.selector.app}' 'web'"),
            Req("Service `web` has at least one endpoint", "endpoints_present web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-svc-selector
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
            """,
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web
              namespace: ts-svc-selector
            spec:
              selector:
                app: web
              ports:
              - port: 80
                targetPort: 80
            """
        ),
        solution_notes="Service selector must match Pod labels (app=web).",
        hints=[
            "`kubectl -n ts-svc-selector get endpoints web` is empty.",
            "Compare the Service selector with the Pod labels.",
            "Change selector to `app: web`.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-15-svc-targetport",
        topic_label="Service / targetPort",
        title="TS-15: Service points at the wrong targetPort",
        namespace="ts-svc-targetport",
        est_minutes=10,
        scenario=dd(
            """
            Service `web` has endpoints but traffic fails: the `targetPort` is
            8080 while the container listens on 80. Fix `targetPort` to 80.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-svc-targetport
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
            """,
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web
              namespace: ts-svc-targetport
            spec:
              selector:
                app: web
              ports:
              - port: 80
                targetPort: 8080
            """
        ),
        requirements=[
            Req("Service `web` targetPort is 80",
                "field_eq service web '{.spec.ports[0].targetPort}' '80'"),
            Req("Service `web` has at least one endpoint", "endpoints_present web"),
        ],
        solution_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-svc-targetport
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
            """,
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web
              namespace: ts-svc-targetport
            spec:
              selector:
                app: web
              ports:
              - port: 80
                targetPort: 80
            """
        ),
        solution_notes="targetPort must match the container port (80).",
        hints=[
            "Endpoints exist, but the targetPort is wrong.",
            "The container listens on 80, not 8080.",
            "Edit `spec.ports[0].targetPort` to 80.",
        ],
    ),
    Lab(
        track="troubleshooting",
        slug="ts-16-svc-nodeport-range",
        topic_label="Service / NodePort",
        title="TS-16: NodePort out of valid range",
        namespace="ts-svc-nodeport",
        est_minutes=10,
        scenario=dd(
            """
            Service `web-np` failed to apply / is invalid because its
            `nodePort: 80` is outside the allowed range (30000-32767). Set a
            valid nodePort `30080` so the NodePort Service works with endpoints.
            """
        ),
        setup_yaml=yaml_join(
            f"""
            apiVersion: apps/v1
            kind: Deployment
            metadata:
              name: web
              namespace: ts-svc-nodeport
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
            """
        ),
        setup_commands=[
            "# The invalid Service below is rejected on purpose; create the fixed one yourself.",
            "kubectl apply -f - <<'CKAD_BROKEN' || true",
            "apiVersion: v1",
            "kind: Service",
            "metadata:",
            "  name: web-np",
            "  namespace: ts-svc-nodeport",
            "spec:",
            "  type: NodePort",
            "  selector:",
            "    app: web",
            "  ports:",
            "  - port: 80",
            "    targetPort: 80",
            "    nodePort: 80",
            "CKAD_BROKEN",
        ],
        requirements=[
            Req("Service `web-np` is NodePort with nodePort 30080",
                dd(
                    """
                    field_eq service web-np '{.spec.type}' 'NodePort' \\
                      && field_eq service web-np '{.spec.ports[0].nodePort}' '30080'
                    """
                )),
            Req("Service `web-np` has at least one endpoint", "endpoints_present web-np"),
        ],
        solution_yaml=yaml_join(
            """
            apiVersion: v1
            kind: Service
            metadata:
              name: web-np
              namespace: ts-svc-nodeport
            spec:
              type: NodePort
              selector:
                app: web
              ports:
              - port: 80
                targetPort: 80
                nodePort: 30080
            """
        ),
        solution_notes="nodePort must be within 30000-32767; use 30080.",
        hints=[
            "Applying nodePort 80 is rejected (out of range).",
            "Valid NodePort range is 30000-32767 by default.",
            "Apply the Service with nodePort 30080.",
        ],
    ),
]

LABS = _CORE + _EXTRA
