# Windows Digital Forensics

**Evidence basis:** Coursework narrative  
**Tools and method:** Linux mount | NTFS | Windows registry

## Objective

Review a Windows disk image while minimizing changes to the evidence and documenting relevant system and user artifacts.

## Method

The lab report describes read-only/noexec mounting, review of the Users directory, deleted-file metadata and Windows registry information.

## Key findings

- **Evidence handling:** The coursework documents use of a loop device and read-only/noexec mount for image-ntfs.raw. The source image and command output are not provided. (Windows evidence report, p. 1).
- **User and deleted-file artifacts:** Public and Student User directories and two deleted PDFs were reported. The report mentions MD5 values but does not provide them. Profile directories do not establish human identity. (Windows evidence report, p. 2).
- **Activity and configuration:** SDelete.zip metadata, Firefox Installer.exe execution and Windows 10 Pro N with VirtualBox, Chrome and Firefox were reported. Execution is not corroborated by a timestamped artifact in the published report. (Windows evidence report, p. 2).

## Business relevance

Explain why evidence preservation, artifact correlation and accurate system context matter in incident response.

## Scope and confidence

Narrative-only source: no image, hash values, screenshots or timestamped registry/ execution records are supplied. Findings are documented coursework observations, not independently confirmed forensic results.

## Files

- [Technical report (PDF)](Technical_Report.pdf)
- [Structured findings (CSV)](findings.csv)
- [Original Windows forensic coursework](evidence/Lab%20Report%20Windows%20Forensic%20Analysis.pdf) — narrative source.

## Attribution

Original CSC620 coursework: Lab Report Windows Forensic Analysis.pdf, pp. 1–2.
