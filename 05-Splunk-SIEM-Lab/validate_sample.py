"""Reproduce sample authentication metrics without a Splunk installation."""
import csv
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

def analyze(path):
    required = {"_time", "event_id", "host", "source_ip", "account"}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if set(reader.fieldnames or []) != required:
            raise ValueError("Unexpected CSV schema")
        rows = list(reader)
    counts = Counter()
    groups = defaultdict(list)
    for row in rows:
        if any(not row[k] for k in required) or row["event_id"] not in {"4624", "4625"}:
            raise ValueError("Missing or unexpected field")
        timestamp = datetime.fromisoformat(row["_time"].replace("Z", "+00:00"))
        if timestamp.utcoffset() is None or timestamp.utcoffset().total_seconds() != 0:
            raise ValueError("Expected UTC timestamp")
        counts[row["event_id"]] += 1
        if row["event_id"] == "4625":
            bucket = timestamp.replace(minute=timestamp.minute // 10 * 10, second=0, microsecond=0)
            groups[bucket, row["source_ip"], row["host"]].append(row["account"])
    flagged = [(bucket.isoformat(), ip, host, len(accounts), len(set(accounts)))
               for (bucket, ip, host), accounts in sorted(groups.items()) if len(accounts) >= 5]
    return len(rows), counts["4625"], counts["4624"], flagged

if __name__ == "__main__":
    result = analyze(Path(__file__).with_name("windows-auth.csv"))
    expected = (7, 6, 1, [("2026-11-12T09:00:00+00:00", "192.0.2.44", "LAB-PC", 5, 2)])
    if result != expected:
        raise SystemExit(f"Sample validation failed: {result!r}")
    print(f"PASS: events={result[0]}, failures={result[1]}, successes={result[2]}")
    for bucket, ip, host, failures, accounts in result[3]:
        print(f"Flagged: {bucket} | {ip} | {host} | failures={failures} | accounts={accounts}")
