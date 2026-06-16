# Hints - TS-28: Init writes to a path the app can't see

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

The init writes /work/index.html but mounts the volume at /data.

</details>

<details><summary>Hint 2</summary>

So the file lands outside the shared volume.

</details>

<details><summary>Hint 3</summary>

Mount the init volume at /work, then recreate the Pod.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
