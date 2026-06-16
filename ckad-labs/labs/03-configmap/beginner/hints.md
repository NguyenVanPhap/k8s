# Hints - ConfigMap (Beginner): Single env var from a ConfigMap

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Create the ConfigMap with `--from-literal=LOG_LEVEL=debug`.

</details>

<details><summary>Hint 2</summary>

In the Pod, use `env[].valueFrom.configMapKeyRef` with name and key.

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.containers.env.valueFrom.configMapKeyRef`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
