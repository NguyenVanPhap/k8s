# Hints - TS-37: PVC stays Pending (bad storageClassName)

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-pvc-sc describe pvc data` -> storageclass not found.

</details>

<details><summary>Hint 2</summary>

StorageClass `fast-nope` does not exist.

</details>

<details><summary>Hint 3</summary>

PVC spec is immutable - delete and recreate without storageClassName.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
