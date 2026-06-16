# Hints - TS-30: Job never completes (command fails)

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-job-fail logs job/migrate` shows the failure.

</details>

<details><summary>Hint 2</summary>

`exit 1` fails every attempt.

</details>

<details><summary>Hint 3</summary>

Delete the Job and re-apply with a command that exits 0.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
