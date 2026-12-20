# Nmap phase inventory

Generated from saved Nmap output; no network activity is performed by this script.

| Phase | Host | TCP port | State | Service label | Source |
|---|---|---:|---|---|---|
| baseline | 127.0.0.1 | 8000 | closed | http-alt | baseline.txt |
| running | 127.0.0.1 | 8000 | open | http-alt | running.txt |
| stopped | 127.0.0.1 | 8000 | closed | http-alt | stopped.txt |

**Expected closed → open → closed transition:** PASS

A service label is not proof of the running application. An independent HTTP request is separate evidence.

SHA-256 values in the CSV fingerprint the saved input files at report-generation time; they do not establish original acquisition or chain of custody.
