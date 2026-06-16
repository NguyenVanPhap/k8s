# Hints - TS-24: Sidecar reads the wrong shared path

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-multi-path logs pair -c reader` loops waiting for the file.

</details>

<details><summary>Hint 2</summary>

The reader mounts at /wrong, not /data.

</details>

<details><summary>Hint 3</summary>

Recreate the Pod with the reader mounting at /data.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
