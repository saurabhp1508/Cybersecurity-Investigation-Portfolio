# Splunk SIEM investigation report

**Case** · Repeated Windows-style logon failures  
**Analyst** · Saurabh Pathare  
**Environment** · Synthetic Windows authentication lab  
**Disposition** · Flagged for review, cause undetermined

## Executive summary

Reproducing the threshold rule against the synthetic dataset identified five failed logons from `192.0.2.44` to
`LAB-PC` across two accounts. A successful logon for one of those
accounts followed at 09:06 UTC. The sequence warrants checking whether
the successful session matches expected activity. The sample contains
insufficient context to determine the cause.

## Scope and evidence

The [sample CSV](windows-auth.csv) has seven synthetic events on
12 November 2026, with timestamps in UTC. Fields include the Windows-style
event ID, host, source IP and account. The sample models failed logons
as 4625 and successful logons as 4624. See
[Microsoft's Audit Logon reference](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/audit-logon).

## Method

1. Count authentication events by event ID and plot failures by minute.
2. Filter for failed logons and group by source IP and destination host
   in fixed ten-minute buckets. Flag groups with five or more failures.
3. Sort all events for the flagged source by timestamp to check which
   accounts were involved and whether a successful logon followed.

The [Splunk searches](splunk-searches.txt) reproduce this workflow when run
against the CSV in Splunk. The included [dashboard](dashboard.html) is an
HTML preview generated from the sample. Counts and findings were independently reproduced with [validate_sample.py](validate_sample.py). Live Splunk ingestion, search and scheduled alert execution are outside the verified scope.

## Event timeline

| UTC | Source IP | Account | Outcome |
| --- | --- | --- | --- |
| 09:01 | 192.0.2.44 | lab-admin | Failure |
| 09:02 | 192.0.2.44 | lab-admin | Failure |
| 09:03 | 192.0.2.44 | lab-user | Failure |
| 09:04 | 192.0.2.44 | lab-user | Failure |
| 09:05 | 192.0.2.44 | lab-admin | Failure |
| 09:06 | 192.0.2.44 | lab-admin | Success |
| 09:06 | 198.51.100.7 | lab-user | Failure |

**Totals** · Seven events, six failures, one success, one flagged source.
The second source recorded one failure and stayed below the threshold.

## Triage and limitations

- Confirm whether the source is expected for each account and review the
  failed logon's status, substatus and logon type in the original records
  if available.
- Review the successful session with endpoint or identity telemetry.
  Escalate if corroborating evidence indicates unauthorized access,
  such as an unexpected source and suspicious activity after logon.
- Fixed buckets can split a burst across two intervals. Shared source IPs
  and legitimate retries can also trigger alerts. The dataset does not
  include original Windows event records or post-logon activity.
