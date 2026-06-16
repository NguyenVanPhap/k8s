# Hints - Jobs (Beginner): A single-completion Job

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl create job hello --image=busybox:1.36 -- sh -c 'echo done'`.

</details>

<details><summary>Hint 2</summary>

Jobs require `restartPolicy: Never` or `OnFailure`.

</details>

<details><summary>Hint 3</summary>

Watch with `kubectl -n lab-jobs-beginner get job hello -w`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
