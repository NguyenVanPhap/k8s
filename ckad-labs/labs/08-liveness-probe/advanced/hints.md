# Hints - Liveness Probe (Advanced): TCP liveness on a Deployment

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

A TCP probe just checks the port accepts a connection.

</details>

<details><summary>Hint 2</summary>

Use `livenessProbe.tcpSocket.port`.

</details>

<details><summary>Hint 3</summary>

Give `initialDelaySeconds` enough time for nginx to bind port 80.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
