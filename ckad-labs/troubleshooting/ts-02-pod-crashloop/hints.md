# Hints - TS-02: Pod in CrashLoopBackOff

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-pod-crashloop logs worker --previous` shows the last exit.

</details>

<details><summary>Hint 2</summary>

`exit 1` ends the container, triggering restart.

</details>

<details><summary>Hint 3</summary>

Use a command that blocks, e.g. `sleep 3600`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
