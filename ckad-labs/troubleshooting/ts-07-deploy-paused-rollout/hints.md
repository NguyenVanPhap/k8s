# Hints - TS-07: Deployment rollout is paused

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-deploy-paused rollout status deploy/web` reports paused.

</details>

<details><summary>Hint 2</summary>

`spec.paused: true` blocks the rollout.

</details>

<details><summary>Hint 3</summary>

`kubectl -n ts-deploy-paused rollout resume deploy/web`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
