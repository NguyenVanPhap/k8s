# Hints - Liveness Probe (Beginner): HTTP liveness

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Liveness restarts the container when it fails repeatedly.

</details>

<details><summary>Hint 2</summary>

Point it at a path the server actually serves (`/`).

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.containers.livenessProbe`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
