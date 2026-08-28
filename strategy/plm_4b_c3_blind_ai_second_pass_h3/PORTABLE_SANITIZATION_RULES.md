# H3 portable sanitization rules

Freeze time: `2026-08-24 22:08:13 +08:00`

## Archive-path rules

- ZIP names and entries are relative, use forward slashes, and contain no drive, UNC root, leading slash, `..`, empty component, ADS separator, hidden file, cache, temporary file, or extraction artifact.
- Package files are created in new role-specific staging roots. No package is edited in place after sealing.

## Content rules

- Text contains no absolute Windows/POSIX path, user/home directory, account name, host name, chat transcript, project title/root, internal progress, historical terminal, correction narrative, expected answer, or reference-stage locator.
- Legal DOI, arXiv, and publisher URLs in primary sources are not sensitive paths.
- The manuscript and primary PDFs are byte-for-byte copies; their scientific content is never sanitized or transformed.
- Any generated instruction/form is neutral, portable UTF-8 text using archive-relative locators only.

## PDF rules

- Candidate-C3 copy must match the controlling hash exactly.
- Metadata is checked for author/creator/producer/title/subject/keywords and local-path or identity leakage. Any identity-bearing metadata is fatal because H3 may not rewrite the controlling PDF.
- Primary-source author metadata is legitimate bibliographic content and is not manuscript identity leakage.

## Scan categories

Each role scan separately reports hits for absolute paths, traversal/unsafe entry names, local identity/account/host markers, project/chat markers, old manuscript/Master markers, correction/history/internal-verdict markers, terminal/progress/expected-answer markers, reference-stage markers, hidden/cache/temp entries, nonblank review fields, and PDF metadata. All unexplained counts must be zero.

## Manifest rules

The embedded payload manifest excludes itself and lists every other entry with SHA-256 and byte count. The external manifest lists every ZIP entry including the embedded manifest. A separate provenance ledger maps each packaged file to a verified project source or to a named H3-generated neutral-template rule. Fresh extraction must reproduce the external manifest exactly.
