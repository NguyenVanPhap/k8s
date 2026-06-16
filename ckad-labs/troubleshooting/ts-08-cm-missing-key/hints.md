# Hints - TS-08: Pod fails - missing ConfigMap key

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-cm-missing-key describe pod app` -> CreateContainerConfigError.

</details>

<details><summary>Hint 2</summary>

The referenced key APP_MODE is absent.

</details>

<details><summary>Hint 3</summary>

Edit the ConfigMap to add it, then delete/recreate the Pod.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
