"""Analyze CSV authentication logs and write a Markdown triage report."""

import argparse
import csv
import ipaddress
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path


def read_failures(path):
    failures = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        required = {"timestamp", "source_ip", "username", "outcome"}
        fields = rows.fieldnames or []
        if not required.issubset(fields):
            raise ValueError("Expected CSV columns: timestamp, source_ip, username, outcome")
        if len(fields) != len(set(fields)):
            raise ValueError("CSV column names must be unique")
        for row in rows:
            try:
                if None in row or any(row[field] is None for field in fields):
                    raise ValueError("expected the same number of fields as the header")
                timestamp = datetime.fromisoformat(row["timestamp"].strip())
                if timestamp.utcoffset() is None:
                    raise ValueError("timestamp requires a UTC offset")
                timestamp = timestamp.astimezone(timezone.utc)
                source_ip = str(ipaddress.ip_address(row["source_ip"].strip()))
                username = row["username"].strip()
                outcome = row["outcome"].strip().lower()
                if not username or outcome not in {"success", "failure"}:
                    raise ValueError("expected a username and success or failure")
            except (ValueError, OverflowError) as error:
                raise ValueError(f"CSV line {rows.line_num}: {error}") from error
            if outcome == "failure":
                failures[source_ip].append((timestamp, username))
    return failures


def detect(failures, threshold, window):
    """Return the busiest rolling window per source IP."""
    for source_ip, events in sorted(failures.items()):
        ordered = sorted(events)
        start = best_start = best_count = 0
        for end, (timestamp, _) in enumerate(ordered):
            while timestamp - ordered[start][0] > window:
                start += 1
            count = end - start + 1
            if count > best_count:
                best_start, best_count = start, count
        if best_count >= threshold:
            yield source_ip, ordered[best_start:best_start + best_count]


def render_report(findings, threshold, minutes):
    lines = [
        "# Authentication triage report",
        "",
        f"Rule: at least {threshold} failures from one IP within {minutes} minutes.",
        "",
        "Each source is summarized by its busiest qualifying window.",
        "Review these findings alongside host and account context.",
    ]
    if not findings:
        lines.extend(["", "No source met the threshold."])
    for source_ip, events in findings:
        accounts = sorted({username for _, username in events})
        lines.extend([
            "",
            f"## {source_ip}",
            "",
            f"- Failures: {len(events)}",
            f"- UTC window: {events[0][0].isoformat()} to {events[-1][0].isoformat()}",
            f"- Distinct accounts: {len(accounts)}",
            "",
            "Accounts:",
            "",
            *[f"    {account}" for account in accounts],
        ])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, default=Path("incident-report.md"))
    parser.add_argument("--threshold", type=int, default=5)
    parser.add_argument("--window-minutes", type=int, default=10)
    args = parser.parse_args()
    if args.threshold < 1 or not 1 <= args.window_minutes <= 525600:
        parser.error("threshold must be positive and window-minutes must be 1–525600")
    try:
        if args.output.resolve() == args.input.resolve() or (
            args.output.exists() and args.output.samefile(args.input)
        ):
            parser.error("output must be a different file from input")
        failures = read_failures(args.input)
        findings = list(detect(failures, args.threshold, timedelta(minutes=args.window_minutes)))
        args.output.write_text(
            render_report(findings, args.threshold, args.window_minutes), encoding="utf-8"
        )
    except (OSError, ValueError, csv.Error, OverflowError) as error:
        parser.error(str(error))
    print(f"Wrote {args.output} with {len(findings)} source IP(s) for review.")


if __name__ == "__main__":
    main()
