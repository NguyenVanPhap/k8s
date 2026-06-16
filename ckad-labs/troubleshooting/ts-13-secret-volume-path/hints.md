# Hints - TS-13: Secret volume mounted at the wrong path

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-secret-path logs app` shows the missing file.

</details>

<details><summary>Hint 2</summary>

The mountPath is /etc/wrong but the app reads /etc/secret.

</details>

<details><summary>Hint 3</summary>

Recreate the Pod with mountPath `/etc/secret`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
