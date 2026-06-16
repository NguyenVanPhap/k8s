# Hints - Startup Probe (Beginner): HTTP startup probe

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Startup probes protect slow-starting containers from liveness kills.

</details>

<details><summary>Hint 2</summary>

Max startup time ~= failureThreshold * periodSeconds.

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.containers.startupProbe`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
