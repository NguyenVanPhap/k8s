# Hints - ConfigMap (Intermediate): Load all keys with envFrom

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`envFrom` imports every key as an env var (no per-key mapping).

</details>

<details><summary>Hint 2</summary>

Under the container: `envFrom: [{configMapRef: {name: settings}}]`.

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.containers.envFrom`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
