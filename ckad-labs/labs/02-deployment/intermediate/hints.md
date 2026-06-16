# Hints - Deployment (Intermediate): Rolling update of the image

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl set image deployment/web web=nginx:1.27` triggers a rolling update.

</details>

<details><summary>Hint 2</summary>

Watch it with `kubectl rollout status deployment/web`.

</details>

<details><summary>Hint 3</summary>

The container name is `web` - that's the `<container>=<image>` key for set image.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
