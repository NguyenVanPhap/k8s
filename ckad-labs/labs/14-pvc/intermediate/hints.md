# Hints - PVC (Intermediate): Mount a claim in a Pod

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Reference the claim with `volumes[].persistentVolumeClaim.claimName`.

</details>

<details><summary>Hint 2</summary>

The Pod stays Pending until the PVC is Bound.

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.volumes.persistentVolumeClaim`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
