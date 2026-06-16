# Hints - TS-14: Service has no endpoints (selector mismatch)

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-svc-selector get endpoints web` is empty.

</details>

<details><summary>Hint 2</summary>

Compare the Service selector with the Pod labels.

</details>

<details><summary>Hint 3</summary>

Change selector to `app: web`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
