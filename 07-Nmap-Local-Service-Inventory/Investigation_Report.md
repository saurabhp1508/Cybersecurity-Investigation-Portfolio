# Nmap local service inventory report

## Scope and method

On 6 December 2026 at 11:37 UTC, the lab checked TCP port 8000 on `127.0.0.1` with Nmap 7.95 on Debian Linux. It used a TCP connect scan before, during, and after running a temporary Python HTTP server bound to loopback. A separate HTTP request checked the service while it was running.

## Observed findings

| Phase | Observed state | Evidence |
| --- | --- | --- |
| Before starting the listener | Closed | [Baseline scan](evidence/baseline.txt) |
| HTTP listener running | Open, with HTTP status 200 | [Running scan](evidence/running.txt) and [HTTP check](evidence/http-check.txt) |
| After stopping the listener | Closed | [Post-shutdown scan](evidence/stopped.txt) |

The port returned to its original state after the listener stopped. Nmap showed `http-alt` as the port label in all three scans, including when the port was closed. The HTTP response is the evidence that the running listener spoke HTTP.

## Limits and analyst follow-up

The result describes one port from the local machine. It does not assess vulnerabilities or reachability from another host. If a port remains open after a planned shutdown, identify the process listening locally and compare it with the expected service before escalating.

## Interview walkthrough

“The lab checks how a known service changes a local TCP inventory. The baseline showed port 8000 closed. While a temporary Python HTTP server was running, Nmap showed the port open and a separate request returned HTTP 200. After shutdown, the port was closed again. I can show the saved outputs and explain why the port label alone does not prove which application was running.”

To reproduce the lab yourself, follow the [Windows instructions](README.md) and record your own observations.
