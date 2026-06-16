# Hints - TS-03: Pod Pending due to nodeSelector

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-pod-pending describe pod app` -> 'didn't match node selector'.

</details>

<details><summary>Hint 2</summary>

No node has label `disktype=nonexistent-ssd`.

</details>

<details><summary>Hint 3</summary>

Delete the Pod and recreate it without that nodeSelector.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
