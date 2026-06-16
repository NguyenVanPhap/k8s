# Hints - Deployment (Advanced): Rollout undo and update strategy

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl rollout history deployment/web` shows revisions; `rollout undo` reverts.

</details>

<details><summary>Hint 2</summary>

After undo, confirm the image with `kubectl get deploy web -o jsonpath='{.spec.template.spec.containers[0].image}'`.

</details>

<details><summary>Hint 3</summary>

Edit `spec.strategy.rollingUpdate` (maxSurge/maxUnavailable) via `kubectl edit` or apply solution.yaml.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
