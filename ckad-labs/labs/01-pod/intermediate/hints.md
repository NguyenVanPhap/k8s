# Hints - Pod (Intermediate): Env vars, labels and resources

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Generate a base Pod with `kubectl run api --image=busybox:1.36 --dry-run=client -o yaml`.

</details>

<details><summary>Hint 2</summary>

Add `env:` entries with name/value, and `resources.requests` under the container.

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.containers.env` and `.resources` show the exact fields.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
