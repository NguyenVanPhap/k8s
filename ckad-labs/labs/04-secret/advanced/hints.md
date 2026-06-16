# Hints - Secret (Advanced): Mount a Secret as a read-only volume

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Define `volumes[].secret.secretName` and a matching `volumeMounts`.

</details>

<details><summary>Hint 2</summary>

Set `readOnly: true` on the volumeMount.

</details>

<details><summary>Hint 3</summary>

Each Secret key becomes a file under the mount path.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
