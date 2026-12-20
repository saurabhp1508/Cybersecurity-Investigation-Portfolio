# Cybersecurity Investigation Portfolio

Saurabh Pathare’s portfolio of SOC, network analysis, and digital forensics projects.

| Project | What it covers |
| --- | --- |
| [Wireshark Network Traffic Analysis](01-Wireshark-Network-Traffic-Analysis/) | IPv4 and TCP conversations, HTTP headers, GeoIP and FTP artifact identification |
| [Windows Digital Forensics](02-Windows-Digital-Forensics/) | Read-only disk image examination, registry observations and deleted-file records |
| [Autopsy Digital Evidence Analysis](03-Autopsy-Digital-Evidence/) | Case setup, image import, and integrity verification evidence |
| [Vulnerability Assessment](04-Vulnerability-Assessment/) | OpenSSL and Apache Struts case studies, severity and remediation |
| [Splunk SIEM Lab](05-Splunk-SIEM-Lab/) | Synthetic Windows authentication logs, detection searches, dashboard preview and investigation report |
| [Python Security Log Analyzer](06-Python-Security-Log-Analyzer/) | Rolling-window detection of repeated login failures and a generated triage report |
| [Nmap Local Service Inventory](07-Nmap-Local-Service-Inventory/) | Local TCP baseline, HTTP listener validation, and shutdown recheck |

The coursework projects document observations from the available lab evidence. The Splunk project uses synthetic logs and includes an HTML dashboard preview. Live Splunk validation is pending.

## Evidence and attribution

- The first three projects summarize coursework. Their project pages link to the original lab reports and identify the available evidence.
- The vulnerability assessment is a coursework literature review. Its project page links to the published sources used for vulnerability and breach context.
- The Splunk and Python log analyzer projects use synthetic authentication logs. The Splunk dashboard is a static preview, and the Python analyzer's sample report is reproducible.
- The Nmap project includes historical loopback scan outputs. The [Week 1 extension](07-Nmap-Local-Service-Inventory/week1/) records assistant-assisted report generation and a separate Python loopback check. Fresh Windows Nmap and Wireshark evidence is pending.
