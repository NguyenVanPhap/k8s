# Hints - Startup Probe (Advanced): all three probes together

Reveal hints one at a time. Try the previous hint before the next.

<details><summary>Hint 1</summary>

Order of effect: startup gates the others until it first succeeds.

</details>

<details><summary>Hint 2</summary>

Mix probe types: httpGet for startup/readiness, tcpSocket for liveness.

</details>

<details><summary>Hint 3</summary>

Validate with `kubectl describe` - watch the probe events.

</details>

---

Full reference: [solution.yaml](./solution.yaml)
