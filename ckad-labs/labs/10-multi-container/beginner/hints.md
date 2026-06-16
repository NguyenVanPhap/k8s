# Hints - Multi-container (Beginner): Sidecar sharing emptyDir

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Both containers must reference the same volume name and mountPath.

</details>

<details><summary>Hint 2</summary>

`emptyDir: {}` is an ephemeral shared scratch volume.

</details>

<details><summary>Hint 3</summary>

`kubectl explain pod.spec.volumes.emptyDir`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
