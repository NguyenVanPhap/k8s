# Hints - Deployment (Beginner): Create and scale

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl create deployment` makes the Deployment; `kubectl scale` changes replicas.

</details>

<details><summary>Hint 2</summary>

Verify with `kubectl -n lab-deploy-beginner get deploy web`.

</details>

<details><summary>Hint 3</summary>

Declarative: set `spec.replicas: 4` and `kubectl apply -f`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
