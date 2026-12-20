# Network Security Assessment and Service Inventory
**Portfolio:** Cybersecurity Investigation Portfolio | Project 07 extension  
**Prepared for:** Saurabh Pathare | **Review date:** 20 December 2026

## 1. Executive summary

The purpose is to establish a baseline of one deliberately controlled TCP service at localhost, detect a change in its availability, confirm the application protocol, and verify restoration after shutdown.

The repository's documented Nmap 7.95 run on 6 December showed TCP/8000 closed, then open during a temporary Python HTTP listener, then closed following shutdown. A separate HTTP request returned 200 while the listener was running. The newly implemented Python parser processed the three original text reports successfully and all seven automated tests passed.

A separate assistant-run Linux experiment on 20 December independently reproduced the same state transition using an ephemeral loopback port (44715) and returned HTTP 200. This is TCP-connect and HTTP evidence, **not a fresh Nmap scan or Wireshark capture**. The original Nmap results are retained unchanged. The user's own Nmap XML export and Wireshark capture remain pending.

## 2. Scope and rules of engagement

- Authorized target: 127.0.0.1 / loopback only; no production, third-party or internet hosts.
- Original test: TCP/8000, Nmap TCP connect (`-sT`); independent rerun: dynamically selected TCP/44715 using Python.
- Test cases: baseline, controlled HTTP listener, shutdown recheck. HTTP status is a separate application-level check.
- Excluded: broad discovery, network exposure verification from another host, exploit execution, vulnerability scanning, personal data or credential collection.
- Success criterion: closed → open → closed, independent HTTP 200 while the listener runs. A different state or HTTP result is a reason to review, not evidence of an attack.

## 3. Methodology and traceability

| Phase | Method | Output |
|---|---|---|
| Establish baseline | Inspect the original TCP connect result before listener activation | [baseline.txt](../evidence/baseline.txt) |
| Activate controlled service | Inspect running Nmap result and independent HTTP check | [running.txt](../evidence/running.txt), [http-check.txt](../evidence/http-check.txt) |
| Validate shutdown | Compare port state after stopping the listener | [stopped.txt](../evidence/stopped.txt) |
| Normalize data | Parse each explicit TCP state; compute SHA-256 and export structured report | [analyze_scans.py](analyze_scans.py), [CSV](outputs/scan_inventory.csv) |
| Test reporting | Validate historical results, XML parsing (synthetic fixture), malformed/wrong inputs and unexpected sequence | [Seven test results](outputs/unit_test_results.txt) |
| Independent control | Start and stop an agent-owned HTTP server and test TCP/HTTP locally | [JSON result](outputs/local_control_check.json) |

The original Nmap records identify the host as up and show service label `http-alt` in all three states. Nmap's label alone does not establish the application protocol; the HTTP check does. No version-detection or vulnerability finding is inferred.

## 4. Results

### Historical Nmap evidence — 6 December 2026 (UTC)

| Phase | Host | Port | State | Independent HTTP check |
|---|---|---:|---|---|
| Baseline | 127.0.0.1 | 8000/tcp | closed | Not performed |
| Listener active | 127.0.0.1 | 8000/tcp | open | 200 |
| Shutdown | 127.0.0.1 | 8000/tcp | closed | Not performed |

Expected transition: **PASS**. Original Nmap 7.95 text outputs are indexed in the [generated summary](outputs/scan_summary.md). The reports preserve source filenames and hashes.

### Independent assisted validation — 20 December 2026

| Phase | Host | Port | State |
|---|---|---:|---|
| Baseline | 127.0.0.1 | 44715/tcp | closed |
| Listener active | 127.0.0.1 | 44715/tcp | open; HTTP 200 |
| Shutdown | 127.0.0.1 | 44715/tcp | closed |

Source: [local_control_check.json](outputs/local_control_check.json). Expected transition: **PASS**. The listener bound only to loopback and was stopped by the script. This validates the control concept without claiming a second Nmap run.

## 5. Risk and recommendations

| Observation | Assessment | Recommendation |
|---|---|---|
| Listener open only while intentionally running | Informational in this controlled local lab; no vulnerability demonstrated | Maintain a baseline of approved listening services; identify unexpected changes before escalation. |
| HTTP 200 confirms the local test service responded | Application behavior verified locally; no claim of encrypted transport or external exposure | Bind test services to loopback, use minimal test content, and stop after use. For real sensitive applications, use appropriate transport protection. |
| Port returns to closed after service shutdown | Expected teardown verified | Repeat inventory after changes and document exceptions, owners and approvals. |
| No fresh packet capture or XML from the user's machine | Evidence gap, not a security finding | Collect Nmap XML and Wireshark PCAPNG using the reproduction guide and repeat the reporting tests. |

In enterprise usage, service inventory supports asset visibility and change validation. Risk depends on actual reachability, service purpose, software/version, sensitivity and compensating controls. An open port is not automatically vulnerable.

## 6. Limitations and sign-off

The existing Nmap output covers a single local host and port. No external reachability, OS fingerprinting, service version detection, exploitability or enterprise exposure was measured. The current workspace lacks Nmap/Wireshark and raw packet-capture permissions; no fresh Nmap capture, PCAP, screenshot or XML was fabricated. XML parser behavior was verified against a **synthetic explicit-port fixture**, not against fresh Nmap XML. The SHA-256 values refer to the saved input bytes read by Python, not independent historical acquisition verification.

Portfolio owner should personally rerun the commands in [Windows_Validation.md](Windows_Validation.md), retain original raw outputs and update the report before claiming the full calendar task is complete.

## 7. Reviewer preparation

- **Why three phases?** Establish expected state, change one variable (listener), verify rollback.
- **Does open mean vulnerable?** No. It means a connection was accepted from the scan vantage point; vulnerability assessment needs additional evidence.
- **Why TCP connect?** The historical Nmap test uses ordinary TCP connections; this is suitable for a simple controlled local inventory.
- **Why HTTP 200?** The separate response demonstrates application behavior, whereas the `http-alt` label can be associated with the port even when closed.
- **Why SHA-256?** It fingerprints the bytes analyzed so later changes can be detected; it cannot prove the entire chain of custody on its own.
- **What remains?** Fresh Nmap XML and Wireshark packet capture from the user's authorized lab, followed by review and documentation.
