# Hints - ConfigMap (Advanced): Mount as a volume with subPath

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Define a `volumes[].configMap` and a matching `volumeMounts`.

</details>

<details><summary>Hint 2</summary>

Use `subPath: index.html` to mount a single file instead of a directory.

</details>

<details><summary>Hint 3</summary>

Without subPath, mounting at a directory replaces its whole contents.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
