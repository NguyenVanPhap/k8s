# Hints - Ingress (Beginner): Single host rule

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl create ingress web --rule='web.local/*=web:80'` scaffolds it.

</details>

<details><summary>Hint 2</summary>

`pathType: Prefix` with path `/` matches everything under the host.

</details>

<details><summary>Hint 3</summary>

`kubectl explain ingress.spec.rules.http.paths`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
