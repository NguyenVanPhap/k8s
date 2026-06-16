# Hints - Init Containers (Intermediate): Init writes a shared file

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Both the init and main container mount the same emptyDir.

</details>

<details><summary>Hint 2</summary>

The init writes the file; the main reads it after init completes.

</details>

<details><summary>Hint 3</summary>

If the main can't find the file, check the mountPath matches.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
