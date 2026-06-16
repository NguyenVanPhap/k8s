# Hints - TS-36: Pod references the wrong PVC name

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-pvc-claim describe pod writer` -> persistentvolumeclaim not found.

</details>

<details><summary>Hint 2</summary>

`kubectl get pvc` shows the real claim name.

</details>

<details><summary>Hint 3</summary>

Recreate the Pod with claimName app-data.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
