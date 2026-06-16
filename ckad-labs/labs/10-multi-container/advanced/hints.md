# Hints - Multi-container (Advanced): Ambassador + resource splits

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Each container has its own `resources` block.

</details>

<details><summary>Hint 2</summary>

The Pod's effective request is the sum of its containers.

</details>

<details><summary>Hint 3</summary>

Verify with `kubectl describe pod proxyapp`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
