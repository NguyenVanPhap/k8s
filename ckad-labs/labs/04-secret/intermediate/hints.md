# Hints - Secret (Intermediate): Load all keys with envFrom

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`envFrom.secretRef` mirrors `configMapRef` but for Secrets.

</details>

<details><summary>Hint 2</summary>

All keys become env vars named after the keys.

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.containers.envFrom.secretRef`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
