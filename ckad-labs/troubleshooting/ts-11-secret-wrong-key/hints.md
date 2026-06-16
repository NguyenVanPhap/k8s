# Hints - TS-11: Pod references a non-existent Secret key

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-secret-key get secret db-cred -o jsonpath='{.data}'`.

</details>

<details><summary>Hint 2</summary>

The referenced key name doesn't exist in the Secret.

</details>

<details><summary>Hint 3</summary>

Recreate the Pod pointing key at `DB_PASSWORD`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
