# Hints - Readiness Probe (Beginner): HTTP GET readiness

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Add `readinessProbe.httpGet` to the container.

</details>

<details><summary>Hint 2</summary>

Readiness gates traffic; it does not restart the container.

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.containers.readinessProbe`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
