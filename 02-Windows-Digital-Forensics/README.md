# Windows Digital Forensics Investigation

**Author:** Saurabh Pathare  
**Category:** Cybersecurity / Digital Forensics / Security Analysis

## Project overview
This project documents investigative methods and results from a controlled lab, using original coursework evidence. The technical report provides scope, methodology, observations, limitations and next steps.

## Tools and techniques
Identify the image and loop device; mount read-only and noexec; inspect Users and Recycle Bin; use chntpw to inspect SAM account information; examine recent-file metadata and registry hives; record timestamps and file hashes.

## Findings
- **Evidence handling:** A Windows image named image-ntfs.raw was attached using losetup and mounted read-only with noexec; df confirmed the mounted volume. (Windows report p. 1)
- **Accounts and deleted files:** The mounted Users directory contained Public and Student User directories; two deleted PDFs were identified under the Student User Documents area, and the source report says MD5 hashes were obtained but does not list the values. (Windows report p. 2)
- **User activity:** The investigation reviewed recent SDelete.zip extraction metadata and recorded a coursework observation of Firefox Installer.exe execution without a corroborating artifact or timestamp in the published evidence. (Windows report p. 2)
- **System configuration:** Registry examination reported Windows 10 Pro N and software including VirtualBox, Chrome and Firefox. (Windows report p. 2)

## Evidence and limitations
The raw image, actual MD5 values and full timestamp records were not supplied. This report summarizes recorded observations and does not claim fresh acquisition or independent validation.

## Repository contents
- `Technical_Report.pdf` — polished technical report
- `findings.csv` — structured findings and source locations
- `evidence/` — original source lab report(s), including embedded screenshots

## Ethical use
Use only evidence you are authorized to analyze. Do not upload private captures, credentials or sensitive personal data.
