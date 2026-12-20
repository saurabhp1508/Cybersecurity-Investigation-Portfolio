# Remaining hands-on validation (Windows)

Complete these steps on your own computer only. Use an empty temporary directory and the loopback address `127.0.0.1`. No external IP, network range, credentials or sensitive data is needed. Do not stop or alter an existing service.

## A. Prepare

1. Install Python 3, Nmap and Wireshark (with the Npcap loopback capture adapter if offered) from their official websites. Verify `nmap --version`, `py --version` and that Wireshark can see the loopback adapter.
2. Open PowerShell in the `week1` directory and create a separate run folder with `New-Item -ItemType Directory -Path my_run`.
3. Check port 8000 before starting the listener:

```powershell
nmap -sT -p 8000 -oN my_run/baseline.txt -oX my_run/baseline.xml 127.0.0.1
```

Continue only if closed. If open or filtered, use another unused high port and consistently substitute it in every command, filter and parser argument. Do not change existing settings.

## B. Capture and observe

Start Wireshark on the loopback capture interface and set capture filter `tcp port 8000` before starting capture. With the listener still stopped, repeat the baseline command from section A so the closed-port response is included in the capture. In another PowerShell window:

```powershell
$lab = Join-Path ([System.IO.Path]::GetTempPath()) ("nmap-lab-" + ([guid]::NewGuid()).ToString())
New-Item -ItemType Directory -Path $lab
py -m http.server 8000 --bind 127.0.0.1 --directory "$lab"
```

In the original PowerShell window:

```powershell
nmap -sT -p 8000 -oN my_run/running.txt -oX my_run/running.xml 127.0.0.1
(Invoke-WebRequest -Uri http://127.0.0.1:8000/ -UseBasicParsing).StatusCode | Out-File my_run/http-check.txt
```

Stop only the temporary server with Ctrl+C, then:

```powershell
nmap -sT -p 8000 -oN my_run/stopped.txt -oX my_run/stopped.xml 127.0.0.1
```

Stop capture and save it as `my_run/loopback_capture.pcapng`. Note exact times in your lab notes. A closed port typically returns a TCP reset; an open listener allows a TCP handshake. Review the actual packets rather than assuming the sequence.

## C. Evidence collection

- [ ] Save screenshots of the real baseline, running, and stopped Nmap outputs.
- [ ] Apply Wireshark display filter `tcp.port == 8000`; identify the SYN/SYN-ACK/ACK handshake during the active phase.
- [ ] Inspect a closed-port response before/after; note whether RST is visible.
- [ ] Locate the controlled HTTP GET/response (if necessary, inspect the TCP stream or decode the test port as HTTP).
- [ ] Save screenshots with the packet list and relevant packet details; record frame numbers, timestamps and meaning.
- [ ] Save the PCAPNG (only test traffic), original scan outputs, and actual observed HTTP status.

Never include unrelated packets, private data or credentials in a public repository.

## D. Analyze and compare

```powershell
py analyze_scans.py --baseline my_run/baseline.xml --running my_run/running.xml --stopped my_run/stopped.xml --out my_run/reports
py -m unittest -v
```

If a Nmap XML file summarizes a port in an aggregate rather than an explicit port entry, keep that XML unchanged and use the corresponding `.txt` files for the report instead. Do not invent a missing state. Review the generated inventory; record differences from the old evidence. Only claim completed steps after personal validation. Upload the new evidence to a separate run folder, leaving the original December 6 data intact.

## E. Catch-up targets

| Target date | Completion |
|---|---|
| 21–22 Dec | Tools set up; run and capture the three phases |
| 23–24 Dec | Run analyzer on own results; label packet-level observations |
| 25–26 Dec | Finalize evidence and compare with report; review potential questions |
| 27–28 Dec | Verify uploaded files and present actual results, limitations, and follow-up |

These are suggested dates; no additional calendar project, certification or interview study is included.
