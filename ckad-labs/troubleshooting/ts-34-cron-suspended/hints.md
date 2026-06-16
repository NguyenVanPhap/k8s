# Hints - TS-34: CronJob is suspended

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-cron-suspend get cronjob nightly` shows SUSPEND True.

</details>

<details><summary>Hint 2</summary>

`kubectl patch cronjob nightly -p '{"spec":{"suspend":false}}'`.

</details>

<details><summary>Hint 3</summary>

Or edit and set suspend: false.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
