# Hints - Secret (Beginner): Env var from a Secret

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl create secret generic ... --from-literal=` creates an Opaque secret.

</details>

<details><summary>Hint 2</summary>

`stringData` lets you write plain text in YAML (auto base64-encoded).

</details>

<details><summary>Hint 3</summary>

Inject with `env[].valueFrom.secretKeyRef`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
