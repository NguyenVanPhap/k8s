# Hints - CronJobs (Advanced): Suspend and startingDeadlineSeconds

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`suspend: true` stops new Jobs from being scheduled.

</details>

<details><summary>Hint 2</summary>

`startingDeadlineSeconds` bounds how late a missed run may start.

</details>

<details><summary>Hint 3</summary>

Resume later with `kubectl patch cronjob maint -p '{"spec":{"suspend":false}}'`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
