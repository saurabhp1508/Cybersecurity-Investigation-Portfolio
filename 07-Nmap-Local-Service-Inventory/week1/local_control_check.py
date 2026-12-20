"""Independent loopback connectivity check; NOT an Nmap scan or packet capture."""
import errno
import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import platform
import socket
import threading
from datetime import datetime, timezone

HOST = "127.0.0.1"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"Authorized local service inventory test\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


def state(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(2)
        result = s.connect_ex((HOST, port))
    return "open" if result == 0 else "closed" if result == errno.ECONNREFUSED else f"undetermined ({result})"


def run():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as reserved:
        reserved.bind((HOST, 0))
        port = reserved.getsockname()[1]
    baseline = state(port)
    if baseline != "closed":
        raise RuntimeError("Selected port was not closed; aborting without touching existing services.")
    server = ThreadingHTTPServer((HOST, port), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        running = state(port)
        conn = http.client.HTTPConnection(HOST, port, timeout=2)
        try:
            conn.request("GET", "/")
            response = conn.getresponse()
            http_status = response.status
            response.read()
        finally:
            conn.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
    stopped = state(port)
    return {
        "observed_at_utc": datetime.now(timezone.utc).isoformat(),
        "environment": f"{platform.system()} / Python {platform.python_version()}",
        "method": "Python TCP connect_ex and HTTP GET; agent-controlled loopback listener",
        "target": HOST, "port": port, "baseline": baseline, "running": running,
        "http_status": http_status, "stopped": stopped,
        "result": "PASS" if (baseline, running, http_status, stopped) == ("closed", "open", 200, "closed") else "REVIEW",
        "limitation": "Independent check only; not Nmap, not Wireshark, not the user's computer."
    }


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    result = run()
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["result"] == "PASS" else 1)
