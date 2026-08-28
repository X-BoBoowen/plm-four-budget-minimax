# H4 portable sanitization rules

Freeze time: `2026-08-26T14:15:13.0316445+08:00`

## Archive names

- All ZIP entries are relative POSIX paths with forward slashes.
- No drive, UNC root, leading slash, `..`, empty/dot component, ADS separator, hidden entry, cache, temporary file, backup, bytecode, extraction artifact, or duplicate entry is allowed.
- ZIP filenames and entry names may not contain Candidate version identifiers, Master identifiers, project names, accounts, or internal phases.

## Text content

- Generated UTF-8 text may contain only neutral role instructions, empty schemas, archive-relative locators, generic bibliographic identifiers, and the controlling manuscript hash.
- It may not contain an absolute Windows/POSIX path, username, home/cache/runtime/temp directory, hostname, project identity, chat record, internal ledger, Candidate-C1/C2/C3, Master-R6, A0/P1/correction history, old scores/verdicts, terminal/progress text, expected answer, or reference-stage locator.
- Legitimate DOI, arXiv, publisher URLs, primary-source authorship, theorem names, and publication metadata are not local identity leakage.

## PDFs and derivatives

- Candidate-C4 and primary PDFs are copied byte-for-byte and never sanitized or transformed.
- Candidate PDF metadata and first page must have no author email, ORCID, author identity, or local path. A fatal identity hit cannot be repaired by rewriting the protected PDF.
- Generated neutral Markdown/TSV files are H4 handoff derivatives, not authoritative scientific sources; provenance and independent hashes are mandatory.

## Scans

Each staging tree, ZIP entry set, ZIP content, and fresh extraction is checked for absolute paths, local accounts/hosts, Codex paths, project/chat/history markers, old Candidate/Master markers, scores/terminals, reference-stage content, email/ORCID/manuscript identity, unsafe entries, hidden/cache/temp artifacts, and nonblank review fields. Every unexplained final count must be zero.

