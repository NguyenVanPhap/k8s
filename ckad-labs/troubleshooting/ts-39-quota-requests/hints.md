# Hints - TS-39: Pods rejected - ResourceQuota requires requests

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-quota-requests describe rs` -> 'must specify requests.cpu'.

</details>

<details><summary>Hint 2</summary>

The ResourceQuota forces requests on all pods.

</details>

<details><summary>Hint 3</summary>

Add resources.requests to the container template.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
