# Hints - TS-20: Liveness probe too aggressive (restarts)

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-probe-liveness describe pod -l app=web` -> Liveness 404.

</details>

<details><summary>Hint 2</summary>

The path /nope returns 404, killing the container.

</details>

<details><summary>Hint 3</summary>

Use path `/`, initialDelaySeconds 5, periodSeconds 10.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
