# Nmap Local Service Inventory

A defensive lab that checks whether a deliberately started HTTP listener appears in a local TCP inventory and disappears after shutdown.

## Run the lab on Windows

Use Nmap and Python 3. Run the commands in PowerShell from this directory. The scope is your own computer at `127.0.0.1`, TCP port `8000`.

1. Check the baseline before starting the listener.

   ```powershell
   nmap -sT -p 8000 -oN baseline.txt 127.0.0.1
   ```

   Continue if port 8000 is closed. If it is already open or filtered, leave the existing service or settings alone and choose a free lab port. Use that port in every command below.

2. In a separate PowerShell window, create an empty temporary directory and start a server bound to loopback.

   ```powershell
   $labDirectory = Join-Path ([System.IO.Path]::GetTempPath()) ("nmap-lab-" + ([guid]::NewGuid()).ToString())
   New-Item -ItemType Directory -Path $labDirectory
   py -m http.server 8000 --bind 127.0.0.1 --directory "$labDirectory"
   ```

3. In the first window, repeat the inventory and confirm HTTP with a local request.

   ```powershell
   nmap -sT -p 8000 -oN running.txt 127.0.0.1
   (Invoke-WebRequest -Uri http://127.0.0.1:8000/ -UseBasicParsing).StatusCode
   ```

4. Press Ctrl+C in the server window, then repeat the same inventory in the first window.

   ```powershell
   nmap -sT -p 8000 -oN stopped.txt 127.0.0.1
   ```

`-sT` makes ordinary TCP connection attempts, `-p` limits the check to one port, and `-oN` saves a human-readable record. The HTTP request confirms the protocol independently of the service label in the Nmap output.

See the [investigation report](Investigation_Report.md) for observed results, original scan outputs, and an interview walkthrough. The recorded run was performed on Linux. The Windows commands above are for reproducing the same lab.

Reference: [Nmap TCP Connect Scan](https://nmap.org/book/scan-methods-connect-scan.html).

## Week 1 project extension

See the [December network security assessment extension](week1/README.md) for automated reporting, historical evidence analysis, passing tests, an independent local control check, and the remaining Windows Nmap/Wireshark validation steps.
