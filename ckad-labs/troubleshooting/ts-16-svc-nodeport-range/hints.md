# Hints - TS-16: NodePort out of valid range

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Applying nodePort 80 is rejected (out of range).

</details>

<details><summary>Hint 2</summary>

Valid NodePort range is 30000-32767 by default.

</details>

<details><summary>Hint 3</summary>

Apply the Service with nodePort 30080.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
