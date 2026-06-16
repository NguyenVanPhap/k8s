# Hints - Multi-container (Intermediate): Log sidecar

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

The sidecar pattern shares a volume to process the main container's output.

</details>

<details><summary>Hint 2</summary>

Both volumeMounts use the same volume name `logs`.

</details>

<details><summary>Hint 3</summary>

Check readiness with `kubectl get pod web` (expect 2/2).

</details>

---

Full reference: [solution.yaml](./solution.yaml)
