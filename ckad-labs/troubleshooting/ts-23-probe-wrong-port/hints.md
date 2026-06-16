# Hints - TS-23: Liveness probe uses the wrong port

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

describe shows 'connection refused' on 8080.

</details>

<details><summary>Hint 2</summary>

nginx serves on 80.

</details>

<details><summary>Hint 3</summary>

Set livenessProbe.httpGet.port to 80.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
