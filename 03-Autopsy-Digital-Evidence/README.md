# Autopsy Digital Evidence Analysis

**Author:** Saurabh Pathare  
**Category:** Cybersecurity / Digital Forensics / Security Analysis

## Project overview
This project documents investigative methods and results from a controlled lab, using original coursework evidence. The technical report provides scope, methodology, observations, limitations and next steps.

## Tools and techniques
Create case and host in Autopsy; import the designated image; record any validation errors and resolution; document hash verification and time-zone context; mount a working copy read-only for supplemental examination.

## Findings
- **Case setup:** The lab documented activation of the environment, starting Autopsy, creation of an evidence locker, creation of a case, and adding a host. (Autopsy report pp. 1, 3)
- **Image import:** Screenshots document an initial image-import failure followed by a successful import; the source attributes the failure to an incorrect hash value. (Autopsy report pp. 3-4)
- **Evidence integrity:** The lab discusses MD5 and SHA-256 hash commands for /srv/lab/usbstick.raw and a read-only mount for filesystem inspection. (Autopsy report pp. 4-6)
- **Documentation:** The report addresses time zones and clock skew as relevant to reconstructing reliable forensic timelines. (Autopsy report p. 3)

## Evidence and limitations
Page 5 shows terminal output for the MD5 and SHA-256 hashes of usbstick.raw. The disk image is unavailable for recomputation. The separate picture-file MD5 and a complete artifact inventory are not provided. An import-success screenshot does not independently establish full chain of custody.

## Repository contents
- `Technical_Report.pdf` — polished technical report
- `findings.csv` — structured findings and source locations
- `evidence/` — original source lab report(s), including embedded screenshots

## Ethical use
Use only evidence you are authorized to analyze. Do not upload private captures, credentials or sensitive personal data.
