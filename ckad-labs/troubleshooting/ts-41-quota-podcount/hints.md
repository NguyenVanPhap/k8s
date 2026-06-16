# Hints - TS-41: Pod-count quota blocks replicas

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-quota-pods describe rs` -> 'exceeded quota: pods'.

</details>

<details><summary>Hint 2</summary>

The quota allows only 1 pod.

</details>

<details><summary>Hint 3</summary>

`kubectl -n ts-quota-pods scale deploy/web --replicas=1`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
