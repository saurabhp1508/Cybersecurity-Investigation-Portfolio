import csv
from pathlib import Path
import tempfile
import unittest
from analyze_scans import analyze, read_scan, write_reports

EVIDENCE = Path(__file__).resolve().parent.parent / "evidence"


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_existing_nmap_evidence(self):
        rows = analyze([EVIDENCE / f"{x}.txt" for x in ("baseline", "running", "stopped")], "127.0.0.1", 8000)
        self.assertEqual([r["state"] for r in rows], ["closed", "open", "closed"])
        self.assertEqual(len({r["sha256"] for r in rows}), 3)
        self.assertTrue(write_reports(rows, self.folder))
        with (self.folder / "scan_inventory.csv").open(newline="") as f:
            self.assertEqual(len(list(csv.DictReader(f))), 3)

    def test_xml_explicit_port_fixture(self):
        # Deliberately synthetic test fixture, not collected scan evidence.
        xml = self.folder / "test.xml"
        xml.write_text('<nmaprun><host><status state="up"/><address addr="127.0.0.1" addrtype="ipv4"/><ports><port protocol="tcp" portid="8000"><state state="open"/><service name="http-alt"/></port></ports></host></nmaprun>')
        self.assertEqual(read_scan(xml, "127.0.0.1", 8000, "running")["state"], "open")

    def test_wrong_host(self):
        with self.assertRaises(ValueError):
            read_scan(EVIDENCE / "running.txt", "127.0.0.2", 8000, "running")

    def test_missing_port(self):
        with self.assertRaises(ValueError):
            read_scan(EVIDENCE / "running.txt", "127.0.0.1", 8001, "running")

    def test_non_loopback_rejected(self):
        with self.assertRaises(ValueError):
            analyze([EVIDENCE / "running.txt"] * 3, "192.0.2.1", 8000)

    def test_unexpected_transition_needs_review(self):
        rows = analyze([EVIDENCE / "running.txt"] * 3, "127.0.0.1", 8000)
        self.assertFalse(write_reports(rows, self.folder))
        self.assertIn("REVIEW", (self.folder / "scan_summary.md").read_text())

    def test_malformed_text(self):
        bad = self.folder / "bad.txt"
        bad.write_text("not a scan")
        with self.assertRaises(ValueError):
            read_scan(bad, "127.0.0.1", 8000, "baseline")

if __name__ == "__main__":
    unittest.main()
