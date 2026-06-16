# Hints - TS-42: Deployment references a missing ServiceAccount

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-missing-sa describe rs` -> 'error looking up service account'.

</details>

<details><summary>Hint 2</summary>

The SA `deploy-bot` is missing.

</details>

<details><summary>Hint 3</summary>

`kubectl -n ts-missing-sa create serviceaccount deploy-bot`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
