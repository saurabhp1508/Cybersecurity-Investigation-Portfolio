# Wireshark Network Traffic Analysis

**Author:** Saurabh Pathare  
**Category:** Cybersecurity / Digital Forensics / Security Analysis

## Project overview
This project documents investigative methods and results from a controlled lab, using original coursework evidence. The technical report provides scope, methodology, observations, limitations and next steps.

## Tools and techniques
If you have the original coursework PCAP, open it in Wireshark; use Statistics > Conversations to sort IPv4/TCP by bytes; isolate a conversation with its display filter; inspect HTTP headers and Follow TCP Stream; examine GeoIP endpoints; inspect FTP data streams and export authorized objects.

## Findings
- **TCP conversations:** Wireshark IPv4 conversation inspection identified 24.6.173.220 and 209.177.86.18 as the highest-volume pair reported in the lab, approximately 655 KB in the overview. A separate filtered view reports approximately 100 KB; the two values refer to different views and are not reconciled in the source. (Packetintrospection.pdf pp. 1-2)
- **HTTP header investigation:** Follow TCP Stream / HTTP inspection revealed X-Slogan header values including “Sniffing the glue holds the internet together” and “Sniff free or die.” (Packetintrospection.pdf pp. 3-4)
- **Geolocation:** Wireshark GeoIP map was used to inspect endpoints; the map screenshot labels 24.6.181.160 near Santa Clara, California, with 682 packets and 711 k bytes as displayed. The screenshot shows a Santa Clara endpoint. It does not establish aggregate traffic for Milpitas. Geolocation is approximate. (Packetintrospection.pdf p. 2)
- **FTP artifact identification:** The lab identified pantheon.jpg in an FTP session and attempted extraction. The browser preview reported an error, so readable image recovery was not confirmed. (Packetintrospection.pdf pp. 5-6)

## Evidence and limitations
No original PCAP is included in the uploaded files. The reported traffic is not, by itself, evidence of compromise. Packet totals and cryptographic hashes cannot be independently recalculated from the PDF screenshots.

## Repository contents
- [Technical report](Technical_Report.pdf)
- [Document11.pdf](evidence/Document11.pdf)
- [Packetintrospection.pdf](evidence/Packetintrospection.pdf)

## Ethical use
Use only evidence you are authorized to analyze. Do not upload private captures, credentials or sensitive personal data.

## Method reference

- [Wireshark User’s Guide](https://www.wireshark.org/docs/wsug_html_chunked/)
- The source coursework also cites *Wireshark 101: Essential Skills for Network Analysis* (2013).
