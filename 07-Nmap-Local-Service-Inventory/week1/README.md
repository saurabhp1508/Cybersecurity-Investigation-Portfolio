# Week 1 project: Network Security Assessment & Nmap

**Calendar window:** 18–24 December 2026 · **Catch-up target:** 28 December 2026

This extension turns the existing local service inventory into a reproducible, evidence-led network assessment. It is an assistant-assisted lab and report, not evidence that the portfolio owner performed the December 20 run on their own Windows computer.

## Deliverables

| Artifact | Purpose |
|---|---|
| [Technical report](Technical_Report.md) | Scope, methods, findings, risk assessment, remediation and limitations |
| [Nmap report generator](analyze_scans.py) | Parses saved plain-text or explicit-port XML records, produces CSV/Markdown and hashes inputs |
| [Scan inventory](outputs/scan_inventory.csv) | Actual output from the repository's December 6 Nmap records |
| [Scan summary](outputs/scan_summary.md) | Human-readable phase comparison |
| [Unit tests](test_analyze_scans.py) / [results](outputs/unit_test_results.txt) | Seven passing checks, including clearly synthetic XML fixture |
| [Independent check](local_control_check.py) / [results](outputs/local_control_check.json) | Fresh December 20 local connectivity and HTTP test in the assistant's Linux workspace |
| [Windows reproduction and packet evidence](Windows_Validation.md) | Complete remaining hands-on Nmap/Wireshark work on an authorized machine |

## Run the existing evidence analysis

From this directory, with Python 3.10+ (no third-party dependencies):

```powershell
python analyze_scans.py --baseline ../evidence/baseline.txt --running ../evidence/running.txt --stopped ../evidence/stopped.txt --out outputs
python -m unittest -v
```

For the independent control check on your own computer, write to a different filename rather than overwriting the recorded assistant-run result:

```powershell
python local_control_check.py --out outputs/my_local_control_check.json
```

The analyzer only reads saved files; it never executes Nmap or contacts a network. It expects a single explicitly reported TCP port on a loopback address. A nonzero return means review or input error. The SHA-256 values fingerprint source files as read, not a historical chain of custody.

## Completion gate

- [x] Review and retain the existing genuine Nmap baseline/running/stopped results.
- [x] Produce automated reporting and seven passing unit tests.
- [x] Perform a fresh independent loopback connectivity/HTTP check in the assistant workspace.
- [x] Document observations, business implications, risk and remediation.
- [ ] Reproduce actual Nmap scans and collect XML on the user's own authorized lab machine.
- [ ] Capture actual loopback packets with Wireshark and save a PCAPNG and screenshots.
- [ ] Compare the fresh results with the old evidence and review/update the report.

Only check the remaining boxes after observing the actual results. No external addresses, third-party networks, exploitation, or vulnerability scanning are within the lab scope.
