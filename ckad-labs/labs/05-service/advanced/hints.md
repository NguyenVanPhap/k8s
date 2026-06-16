# Hints - Service (Advanced): Multi-port with named targetPort

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

When a Service has >1 port, every port entry must have a `name`.

</details>

<details><summary>Hint 2</summary>

`targetPort` can reference a container port by its name (e.g. `http`).

</details>

<details><summary>Hint 3</summary>

`kubectl explain service.spec.ports`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
