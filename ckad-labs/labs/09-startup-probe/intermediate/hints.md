# Hints - Startup Probe (Intermediate): protect a slow starter

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

While the startup probe runs, liveness/readiness are disabled.

</details>

<details><summary>Hint 2</summary>

Startup budget (failureThreshold*periodSeconds) must exceed the 15s start.

</details>

<details><summary>Hint 3</summary>

Both probes can share the same exec check here.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
