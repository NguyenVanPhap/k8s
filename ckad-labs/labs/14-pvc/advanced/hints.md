# Hints - PVC (Advanced): Persisted data survives Pod restart

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

The PVC volume is declared in the Pod template (`spec.template.spec.volumes`).

</details>

<details><summary>Hint 2</summary>

ReadWriteOnce allows a single node to mount read-write - fine for 1 replica.

</details>

<details><summary>Hint 3</summary>

Delete the Pod and confirm `/data/log.txt` keeps growing (data persists).

</details>

---

Full reference: [solution.yaml](./solution.yaml)
