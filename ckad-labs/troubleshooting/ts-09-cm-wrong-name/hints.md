# Hints - TS-09: Pod references the wrong ConfigMap name

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-cm-wrong-name get cm` shows the real name.

</details>

<details><summary>Hint 2</summary>

The Pod's configMapKeyRef.name is misspelled.

</details>

<details><summary>Hint 3</summary>

Recreate the Pod pointing at `app-config`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
