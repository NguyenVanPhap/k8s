# Hints - TS-40: Container exceeds LimitRange maximum

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-limitrange describe rs` -> 'maximum cpu usage per Container'.

</details>

<details><summary>Hint 2</summary>

The LimitRange max cpu is 200m; the Deployment asks for 2.

</details>

<details><summary>Hint 3</summary>

Set the CPU limit to 100m.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
