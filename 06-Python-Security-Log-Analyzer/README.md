# Python Security Log Analyzer

A SOC portfolio project that reads authentication logs and flags source IPs
with repeated login failures. The included CSV uses synthetic events and
documentation IP addresses.

## Run the demo

Requires Python 3.11 or later and uses only the standard library.
From this directory, run:

```console
python analyzer.py samples/authentication.csv --output incident-report.md
```

On Windows, use `py` if `python` is unavailable. Compare your output with
[samples/incident-report.md](samples/incident-report.md). Use
`--threshold` and `--window-minutes` to tune the rule.

## Input and detection

Provide a UTF-8 CSV with `timestamp,source_ip,username,outcome`.
Use ISO 8601 timestamps with a UTC offset or `Z`, an IPv4 or IPv6 address,
a username, and an outcome of `success` or `failure`. The script sorts
failures by time and reports the busiest rolling window per source.
By default, five failures in ten minutes trigger a finding. Events exactly
ten minutes apart count in the same window. Successful logins do not
contribute to the count or reset it.

The sample produces one finding for `192.0.2.44` across two lab accounts.
Multiple accounts from one IP warrant review. Shared gateways, legitimate
retry behavior, and other host evidence can affect interpretation. This
project accepts normalized CSV input and does not read Windows EVTX directly.

## Reproduced sample results

The synthetic sample produced five failures across two lab accounts from 09:00 to 09:10 UTC. With `--window-minutes 9`, no source qualified. The [sample output](samples/incident-report.md) records the default settings.
