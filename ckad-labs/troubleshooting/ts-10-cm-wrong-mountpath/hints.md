# Hints - TS-10: ConfigMap volume mounted at the wrong path

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-cm-mountpath logs web` shows the missing file path.

</details>

<details><summary>Hint 2</summary>

The mountPath does not match where the command reads.

</details>

<details><summary>Hint 3</summary>

Set mountPath to `/usr/share/nginx/html/index.html` with subPath index.html.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
