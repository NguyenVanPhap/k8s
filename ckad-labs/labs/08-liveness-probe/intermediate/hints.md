# Hints - Liveness Probe (Intermediate): exec with thresholds

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`failureThreshold` is how many consecutive fails before a restart.

</details>

<details><summary>Hint 2</summary>

`test -f` returns 0 while the file exists.

</details>

<details><summary>Hint 3</summary>

Keep `periodSeconds` reasonable so the probe isn't too aggressive.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
