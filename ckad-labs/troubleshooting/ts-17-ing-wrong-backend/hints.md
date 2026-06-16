# Hints - TS-17: Ingress points at a non-existent backend Service

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-ing-backend describe ingress web` shows the backend.

</details>

<details><summary>Hint 2</summary>

`kubectl get svc` lists the real Service name.

</details>

<details><summary>Hint 3</summary>

Edit backend.service.name to `web`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
