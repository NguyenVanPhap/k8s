# Hints - TS-06: Deployment Pods Pending (impossible resource request)

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-deploy-resources describe pod` -> 'Insufficient memory'.

</details>

<details><summary>Hint 2</summary>

The request (9000Gi) exceeds node capacity.

</details>

<details><summary>Hint 3</summary>

Edit `resources.requests.memory` to `64Mi`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
