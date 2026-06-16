# Hints - TS-19: Ingress has an invalid path/pathType

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Applying a path without a leading '/' is rejected.

</details>

<details><summary>Hint 2</summary>

Set `path: /` and `pathType: Prefix`.

</details>

<details><summary>Hint 3</summary>

Re-apply the corrected Ingress.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
