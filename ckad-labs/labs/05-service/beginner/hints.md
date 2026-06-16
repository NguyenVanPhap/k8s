# Hints - Service (Beginner): Expose a Deployment with ClusterIP

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl expose deployment web --port=80 --target-port=80` is fastest.

</details>

<details><summary>Hint 2</summary>

Confirm endpoints with `kubectl -n lab-svc-beginner get endpoints web`.

</details>

<details><summary>Hint 3</summary>

No endpoints usually means the selector doesn't match Pod labels.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
