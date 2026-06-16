# Hints - PVC (Beginner): Create and bind a claim

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Omitting `storageClassName` uses the cluster default.

</details>

<details><summary>Hint 2</summary>

A PVC stays Pending until a PV binds (dynamic provisioning is automatic).

</details>

<details><summary>Hint 3</summary>

`kubectl -n lab-pvc-beginner get pvc data`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
