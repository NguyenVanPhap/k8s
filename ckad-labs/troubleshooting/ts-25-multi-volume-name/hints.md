# Hints - TS-25: volumeMount references an undefined volume

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Creating the Pod fails validation: volume 'data' not found.

</details>

<details><summary>Hint 2</summary>

The volume is named `data-vol` but the mount references `data`.

</details>

<details><summary>Hint 3</summary>

Rename so both are `data`, then recreate the Pod.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
