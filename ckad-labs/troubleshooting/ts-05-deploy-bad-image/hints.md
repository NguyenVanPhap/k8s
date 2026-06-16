# Hints - TS-05: Deployment rollout stuck on a bad image

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

`kubectl -n ts-deploy-image rollout status deploy/api` hangs.

</details>

<details><summary>Hint 2</summary>

`kubectl get pods` shows ErrImagePull on the new ReplicaSet.

</details>

<details><summary>Hint 3</summary>

`kubectl -n ts-deploy-image set image deploy/api api=nginx:1.27`.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
