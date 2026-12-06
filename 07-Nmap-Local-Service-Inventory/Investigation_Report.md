# Nmap local service inventory report

## Investigation question

Does a deliberately started localhost HTTP service change the TCP inventory, and does stopping it return the port to baseline?

| Phase | Expected state on 8000/tcp | Evidence to record |
| --- | --- | --- |
| Baseline | Closed | `baseline.txt` |
| HTTP listener running | Open and local HTTP response 200 | `running.txt` and the HTTP status |
| Listener stopped | Closed | `stopped.txt` |

These are expected results for a free port with the lab listener as the only change. Record the actual states, scan time, and Nmap version when running the lab. An open port confirms that a listener accepted a connection from this vantage point. It does not establish whether a service is vulnerable or reachable from another host. If the port stays open after shutdown, check which local process owns the listener before drawing a conclusion.

## Interview walkthrough

“I designed a three-step check for changes to a local service inventory. I chose a single TCP port and kept the target on loopback. I checked the baseline, started a temporary HTTP listener, and planned a second scan plus an HTTP request to confirm the service. Then I stopped the listener and checked again. The useful part for SOC work is the before-and-after evidence: I can explain how I would distinguish an expected change from a listener that needs investigation.”

After completing the lab, replace “planned” with what you actually observed and reference the three output files.
