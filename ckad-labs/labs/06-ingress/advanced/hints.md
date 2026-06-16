# Hints - Ingress (Advanced): Exact path + default backend

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`pathType: Exact` matches only the exact path, no subpaths.

</details>

<details><summary>Hint 2</summary>

`spec.ingressClassName` selects which controller handles the Ingress.

</details>

<details><summary>Hint 3</summary>

`kubectl create ingress web --class=nginx --rule='api.local/healthz=web:80'` then set pathType Exact.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
