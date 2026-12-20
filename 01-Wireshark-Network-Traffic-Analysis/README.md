# Network Traffic Analysis

**Evidence basis:** Coursework with screenshots  
**Tools and method:** Wireshark | Packet investigation

## Objective

Interpret captured network traffic and distinguish observable protocol artifacts from security conclusions.

## Method

Inspect IPv4 conversation statistics; narrow the view with filters; follow TCP streams; review GeoIP output and the FTP session.

## Key findings

- **Conversation analysis:** The coursework reports approximately 655 k bytes for the leading IPv4 pair. A separate filtered view reports approximately 100 k bytes. These are different views; no packet count or reconciled total is established. (Packetintrospection.pdf, pp. 1–2).
- **HTTP and GeoIP:** HTTP X-Slogan headers were visible. A GeoIP map labels an endpoint near Santa Clara (682 packets; 711 k bytes as displayed). Approximate location is not proof of identity or activity in Milpitas. (Packetintrospection.pdf, pp. 2–4).
- **FTP artifact:** The filename pantheon.jpg appears in the FTP stream; the browser displays an error on attempted viewing. Successful image recovery is not established. (Packetintrospection.pdf, pp. 5–6).

## Business relevance

Prioritize high-volume connections for investigation, interpret application-layer metadata and avoid mistaking indicators for confirmed malicious behavior.

## Scope and confidence

The underlying capture is not included. Screenshot observations are reviewable but cannot be independently replayed; the packet counts and recovery outcome must not be overstated.

## Files

- [Technical report (PDF)](Technical_Report.pdf)
- [Structured findings (CSV)](findings.csv)
- [Original packet-introspection coursework](evidence/Packetintrospection.pdf) — original lab evidence; contains raw HTTP headers, not intended for public presentation.

## Attribution

Original CSC620 packet-introspection coursework, attributed as academic lab material. Wireshark User Guide: https://www.wireshark.org/docs/wsug_html_chunked/
