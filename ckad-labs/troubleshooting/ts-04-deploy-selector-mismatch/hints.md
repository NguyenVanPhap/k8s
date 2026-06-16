# Hints - TS-04: Deployment selector/template label mismatch

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Compare `spec.selector.matchLabels` with `spec.template.metadata.labels`.

</details>

<details><summary>Hint 2</summary>

They must be identical (the selector is immutable).

</details>

<details><summary>Hint 3</summary>

Edit the template label to `app: web`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
