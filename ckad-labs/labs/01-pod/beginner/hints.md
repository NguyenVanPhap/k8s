# Hints - Pod (Beginner): Run a single Pod

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl run` can create a single Pod imperatively.

</details>

<details><summary>Hint 2</summary>

Add `--port=80 --labels=app=web` to set the port and label in one shot.

</details>

<details><summary>Hint 3</summary>

Declarative: `kubectl run web --image=nginx:1.27 --port=80 --labels=app=web --dry-run=client -o yaml > pod.yaml`, then `kubectl apply -f pod.yaml`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
