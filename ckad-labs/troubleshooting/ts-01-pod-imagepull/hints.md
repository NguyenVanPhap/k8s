# Hints - TS-01: Pod stuck in ImagePullBackOff

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-pod-imagepull describe pod web` shows the pull error.

</details>

<details><summary>Hint 2</summary>

The image tag does not exist in the registry.

</details>

<details><summary>Hint 3</summary>

Recreate the Pod with image `nginx:1.27` (delete+apply, Pods are immutable on image edit only via recreate).

</details>

---

Full reference: [solution.yaml](./solution.yaml)
