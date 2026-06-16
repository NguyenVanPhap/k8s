# Hints - TS-22: Startup probe budget too short

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Startup budget = failureThreshold * periodSeconds (here 1s).

</details>

<details><summary>Hint 2</summary>

The app needs ~12s; the probe kills it at 1s.

</details>

<details><summary>Hint 3</summary>

Raise failureThreshold to 20 and periodSeconds to 2 (40s budget). Recreate the Pod.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
