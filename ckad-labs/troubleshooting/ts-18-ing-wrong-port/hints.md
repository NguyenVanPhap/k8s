# Hints - TS-18: Ingress backend uses the wrong Service port

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Compare the Ingress backend port to `kubectl get svc web`.

</details>

<details><summary>Hint 2</summary>

The Service port is 80, not 8080.

</details>

<details><summary>Hint 3</summary>

Set backend.service.port.number to 80.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
