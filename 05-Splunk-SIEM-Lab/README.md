# Splunk authentication monitoring prototype

The CSV contains synthetic Windows-style events. Event 4625 represents failed
logon and event 4624 represents successful logon. See Microsoft's
[Audit Logon reference](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/audit-logon).

## Run the lab

1. In your Splunk lab, create an index named `auth_lab`.
2. Upload `windows-auth.csv` through Add Data. Set the source type to
   `auth_lab_csv` using CSV field extraction. Check in the preview that
   `_time` uses the first column and that all five columns are extracted.
3. Set the search time picker to All time and run the searches in
   `splunk-searches.txt`. Save the first three as dashboard panels.
4. For a scheduled rule, use cron `*/10 * * * *`, earliest `-10m@m`,
   latest `@m`, and trigger when the number of results is greater than zero.
   The dated sample is for historical replay with All time. To exercise the
   scheduled alert, import a copy with the same relative event timing inside
   a recent completed ten-minute window and run that window.
5. Compare your dashboard with `dashboard.html` and save a screenshot from
   your own Splunk instance once the panels display the expected values.

The rule groups by source and host in fixed ten-minute UTC buckets.
Activity straddling two buckets can escape this threshold. A live deployment
also needs to account for delayed ingestion.

The HTML preview and findings were verified against the CSV locally.
The included Python validator independently reproduces the sample counts and flag. Run `python validate_sample.py` from this folder. Live Splunk ingestion, dashboard rendering and alert execution are outside the verified scope.

## Project files

- [Sample validation script](validate_sample.py) — independent Python reproduction
- [Investigation report](SIEM_Investigation_Report.md)
- [HTML dashboard preview](dashboard.html) — download and open in a browser
- [Splunk searches](splunk-searches.txt)
- [Synthetic Windows authentication logs](windows-auth.csv)
