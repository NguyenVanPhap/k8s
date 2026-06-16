# Hints - Ingress (Intermediate): Path-based fanout

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Multiple `--rule` flags on the same host create multiple paths.

</details>

<details><summary>Hint 2</summary>

Each path needs its own `backend.service`.

</details>

<details><summary>Hint 3</summary>

Confirm with `kubectl -n lab-ing-intermediate describe ingress fanout`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
