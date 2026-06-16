# Hints - TS-27: Pod stuck in Init (init never completes)

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-init-stuck logs app -c init` shows the failure.

</details>

<details><summary>Hint 2</summary>

`exit 1` never lets the Pod progress past Init.

</details>

<details><summary>Hint 3</summary>

Make the init command succeed, then recreate the Pod.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
