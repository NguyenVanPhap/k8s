# Hints - Readiness Probe (Intermediate): exec readiness gate

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

An `exec` probe passes when the command exits 0.

</details>

<details><summary>Hint 2</summary>

`cat /tmp/ready` fails until the file exists.

</details>

<details><summary>Hint 3</summary>

Give the probe time via `periodSeconds`; readiness will flip once the file appears.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
