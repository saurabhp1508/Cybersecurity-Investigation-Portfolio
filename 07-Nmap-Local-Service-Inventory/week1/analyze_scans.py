"""Convert saved, authorized single-host Nmap text/XML reports to a phase inventory."""
import argparse
import csv
import hashlib
import ipaddress
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PHASES = ("baseline", "running", "stopped")
FIELDS = ("phase", "host", "port", "protocol", "state", "service_label", "source_file", "sha256")
VALID_STATES = {"open", "closed", "filtered", "unfiltered", "open|filtered", "closed|filtered"}


def read_scan(path: Path, host: str, port: int, phase: str) -> dict:
    raw = path.read_bytes()
    if path.suffix.lower() == ".xml":
        root = ET.fromstring(raw)
        if root.tag != "nmaprun":
            raise ValueError(f"{path.name}: not Nmap XML")
        matches = []
        for h in root.findall("host"):
            status = h.find("status")
            if status is None or status.get("state") != "up":
                continue
            if not any(a.get("addr") == host for a in h.findall("address")):
                continue
            for p in h.findall("ports/port"):
                if p.get("protocol") == "tcp" and p.get("portid") == str(port):
                    state = p.find("state")
                    service = p.find("service")
                    matches.append((state.get("state") if state is not None else "",
                                    service.get("name", "") if service is not None else ""))
    else:
        txt = raw.decode("utf-8-sig")
        # Accept the literal target or a hostname followed by the target in parentheses.
        headers = re.findall(r"^Nmap scan report for (.+)$", txt, re.M)
        hosts = [h.strip().removesuffix(")").rsplit("(", 1)[-1] for h in headers]
        if hosts != [host] or not re.search(r"^Host is up\b", txt, re.M):
            raise ValueError(f"{path.name}: expected exactly one up host ({host})")
        matches = re.findall(rf"^{port}/tcp\s+(\S+)\s+(\S+)", txt, re.M)
    if len(matches) != 1 or matches[0][0] not in VALID_STATES:
        raise ValueError(f"{path.name}: expected exactly one valid explicit TCP port {port} result")
    state, service = matches[0]
    return dict(zip(FIELDS, (phase, host, port, "tcp", state, service or "unknown",
                             path.name, hashlib.sha256(raw).hexdigest())))


def analyze(paths, host, port):
    # This reporting tool performs no scanning or network requests.
    if not ipaddress.ip_address(host).is_loopback:
        raise ValueError("This lab reporter only accepts loopback targets.")
    if not 1 <= port <= 65535:
        raise ValueError("Invalid TCP port.")
    return [read_scan(Path(p), host, port, phase) for phase, p in zip(PHASES, paths, strict=True)]


def write_reports(rows, output):
    output.mkdir(parents=True, exist_ok=True)
    with (output / "scan_inventory.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    observed = [r["state"] for r in rows]
    matched = observed == ["closed", "open", "closed"]
    md = ["# Nmap phase inventory", "",
          "Generated from saved Nmap output; no network activity is performed by this script.", "",
          "| Phase | Host | TCP port | State | Service label | Source |",
          "|---|---|---:|---|---|---|"]
    for r in rows:
        md.append(f"| {r['phase']} | {r['host']} | {r['port']} | {r['state']} | {r['service_label']} | {r['source_file']} |")
    md += ["", f"**Expected closed → open → closed transition:** {'PASS' if matched else 'REVIEW'}",
           "", "A service label is not proof of the running application. An independent HTTP request is separate evidence.",
           "", "SHA-256 values in the CSV fingerprint the saved input files at report-generation time; they do not establish original acquisition or chain of custody.", ""]
    (output / "scan_summary.md").write_text("\n".join(md), encoding="utf-8")
    return matched


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for phase in PHASES:
        p.add_argument(f"--{phase}", required=True, type=Path)
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", default=8000, type=int)
    p.add_argument("--out", required=True, type=Path)
    a = p.parse_args()
    try:
        rows = analyze([getattr(a, phase) for phase in PHASES], a.host, a.port)
        passed = write_reports(rows, a.out)
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print("PASS: expected transition" if passed else "REVIEW: unexpected transition")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
