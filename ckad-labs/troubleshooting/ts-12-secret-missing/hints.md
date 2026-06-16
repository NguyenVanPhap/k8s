# Hints - TS-12: Pod references a Secret that does not exist

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-secret-missing describe pod app` -> secret not found.

</details>

<details><summary>Hint 2</summary>

`kubectl create secret generic api-cred --from-literal=API_KEY=topsecret`.

</details>

<details><summary>Hint 3</summary>

Then delete/recreate the Pod.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
