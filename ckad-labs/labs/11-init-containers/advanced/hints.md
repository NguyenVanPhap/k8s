# Hints - Init Containers (Advanced): Two ordered inits

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Init containers run sequentially in the order listed.

</details>

<details><summary>Hint 2</summary>

step2 depends on step1's output file - order matters.

</details>

<details><summary>Hint 3</summary>

Inspect progress with `kubectl describe pod app` (Init: phases).

</details>

---

Full reference: [solution.yaml](./solution.yaml)
