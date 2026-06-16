# Hints - Init Containers (Beginner): One init that waits

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Init containers run to completion, in order, before app containers.

</details>

<details><summary>Hint 2</summary>

Use `spec.initContainers` (a sibling of `spec.containers`).

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.initContainers`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
