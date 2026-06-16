# Hints - Pod (Advanced): command/args and securityContext

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Pod-level `securityContext.runAsUser` differs from the container-level one.

</details>

<details><summary>Hint 2</summary>

`command` overrides ENTRYPOINT; `args` overrides CMD.

</details>

<details><summary>Hint 3</summary>

See `kubectl explain pod.spec.securityContext` and `pod.spec.containers.securityContext`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
