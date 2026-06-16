# Hints - TS-38: Deployment references a missing PVC

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

describe the Pending pod -> claim 'state-pvc' not found.

</details>

<details><summary>Hint 2</summary>

The PVC is named `state`.

</details>

<details><summary>Hint 3</summary>

Edit the template volume's claimName to `state`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
