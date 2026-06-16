# Hints - TS-32: Job never finishes (long-running command)

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-job-running get job batch` shows 0 completions.

</details>

<details><summary>Hint 2</summary>

`sleep 3600` never exits, so the Job can't complete.

</details>

<details><summary>Hint 3</summary>

Recreate with a command that finishes quickly.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
