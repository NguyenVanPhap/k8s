# Hints - TS-43: Deployment scaled to zero

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-scaled-zero get deploy web` shows 0/0.

</details>

<details><summary>Hint 2</summary>

Replicas is 0.

</details>

<details><summary>Hint 3</summary>

`kubectl -n ts-scaled-zero scale deploy/web --replicas=2`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
