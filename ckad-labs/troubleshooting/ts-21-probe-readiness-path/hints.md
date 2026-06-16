# Hints - TS-21: Readiness probe wrong path keeps Pod out of Service

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Empty endpoints + Pods not Ready points at readiness.

</details>

<details><summary>Hint 2</summary>

`/healthz` returns 404 on nginx.

</details>

<details><summary>Hint 3</summary>

Set readiness path to `/`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
