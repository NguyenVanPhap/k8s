# Hints - TS-15: Service points at the wrong targetPort

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Endpoints exist, but the targetPort is wrong.

</details>

<details><summary>Hint 2</summary>

The container listens on 80, not 8080.

</details>

<details><summary>Hint 3</summary>

Edit `spec.ports[0].targetPort` to 80.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
