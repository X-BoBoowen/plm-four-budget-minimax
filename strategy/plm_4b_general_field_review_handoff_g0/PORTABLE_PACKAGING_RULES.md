# Portable packaging rules

## Exact flat whitelist

The ZIP contains exactly these ten root entries and no directory entries:

1. `anonymous_manuscript.pdf`
2. `README.md`
3. `GENERAL_REVIEW_INSTRUCTIONS.md`
4. `ICLR_STYLE_REVIEW_FORM.md`
5. `TECHNICAL_ISSUE_LOG.md`
6. `NOVELTY_AND_CITATION_LOG.md`
7. `EXPERTISE_SCOPE_AND_CONFLICT_FORM.md`
8. `RETURN_FILE_CHECKLIST.md`
9. `PACKAGE_MANIFEST.tsv`
10. `CANDIDATE_SHA256.txt`

## Portable source and derivative rules

- `G0-COPY-PDF`: copy the controlling Candidate PDF byte-identically; source, staging, ZIP, and fresh-extraction hashes must all equal `5916B63AD9AD7AB792B339419E3DB8F537A087F62685FDBDCA393B5DCE14F568`.
- `G0-COPY-TEXT`: copy a frozen-compatible package-source text byte-identically into staging; source and derivative hashes must match.
- `G0-MANIFEST-9`: serialize LF-terminated UTF-8 TSV rows for the other nine entries, sorted by archive name, with SHA-256 and byte size. `PACKAGE_MANIFEST.tsv` excludes only itself to avoid a self-hash cycle.
- `G0-EXTERNAL-MANIFEST-10`: serialize a complete external TSV for all ten ZIP entries.
- `G0-ZIP`: create one ZIP from the flat staging root without absolute names, backslashes, drive names, parent traversal, hidden entries, or temporary/cache entries.

Every reviewer-facing text source and generated text payload begins with:

`PORTABLE EXTERNAL-HANDOFF DERIVATIVE — NOT AN AUTHORITATIVE PROJECT SOURCE`

followed by one blank line. The banner is operational provenance, not a scientific or review conclusion.

## Ledgers

The external derivation ledger records source relative path, source SHA-256, rule IDs, exact operation count, archive path, and derivative SHA-256 for every entry. No public ledger discloses an absolute source path. The ZIP itself contains no additional ledger beyond its authorized manifest.

## Scan and extraction gates

All text, PDF metadata/text, ZIP names, and manifests are scanned for H1-R1 sensitive categories plus G0-specific forbidden content. A fresh extraction must reproduce the exact ten-entry set and all hashes. No scan non-hit establishes manuscript correctness or novelty.
