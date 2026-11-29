# Cybersecurity portfolio roadmap

**3 November–15 December 2026** · SOC and Blue Team focus

| Week | Project | Deliverable |
| --- | --- | --- |
| 1 · 3–10 Nov | Use Wireshark to review DNS, TCP, HTTP and TLS in authorized lab traffic. Record and explain unusual patterns. | Packet-analysis report with annotated screenshots. |
| 2 · 11–17 Nov | Ingest Windows security logs in Splunk or Wazuh. Review failed logins and create an alert and dashboard. | Dashboard screenshot and investigation report. |
| 3 · 18–24 Nov | Run the Python analyzer against synthetic authentication logs. Review the flagged source and document the rule and its limits. | Python script, sample CSV, generated report and README for GitHub. |
| 4 · 25 Nov–1 Dec | Build a Windows authentication timeline from sample records. Correlate failed and successful logons by time, host and account where fields are available. | Timeline CSV and short triage write-up with evidence and uncertainties. |
| 5 · 2–8 Dec | Tune the Week 2 SIEM rule using labeled synthetic examples. Compare expected and actual alerts for normal retries and repeated failures. | Detection rule, validation table and a note explaining the selected threshold. |
| 6 · 9–15 Dec | Write a SOC case study that brings together the SIEM alert, log timeline and Python output. Summarize findings and escalation criteria. | Case study, updated portfolio README and a two-minute interview walkthrough. |
