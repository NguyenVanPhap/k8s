# Hints - CronJobs (Intermediate): Concurrency and history limits

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`concurrencyPolicy: Forbid` skips a run if the previous one is still active.

</details>

<details><summary>Hint 2</summary>

History limits control how many finished Jobs are retained.

</details>

<details><summary>Hint 3</summary>

All three are top-level under `cronjob.spec`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
