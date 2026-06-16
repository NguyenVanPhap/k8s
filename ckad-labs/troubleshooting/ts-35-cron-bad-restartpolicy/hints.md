# Hints - TS-35: CronJob jobTemplate has invalid restartPolicy

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Applying the CronJob is rejected due to restartPolicy Always.

</details>

<details><summary>Hint 2</summary>

Batch pods only allow OnFailure or Never.

</details>

<details><summary>Hint 3</summary>

Apply the corrected CronJob.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
