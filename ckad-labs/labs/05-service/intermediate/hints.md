# Hints - Service (Intermediate): NodePort service

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

NodePort must be in the 30000-32767 range by default.

</details>

<details><summary>Hint 2</summary>

Imperative `create service nodeport` won't set the right selector - edit it to `app=web`.

</details>

<details><summary>Hint 3</summary>

Easiest is to apply the declarative Service in solution.yaml.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
