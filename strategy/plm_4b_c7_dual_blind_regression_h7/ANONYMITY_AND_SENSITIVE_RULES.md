# H7 Anonymity and Sensitive-Information Rules

Frozen before staging.

1. The Candidate payload must be byte-identical to the controlling PDF.
2. Candidate PDF metadata must contain no author, account, email, ORCID,
   affiliation, local path, host name, or project identity.
3. Primary-source author/title/DOI/arXiv metadata in the M-only BBM paper is
   legitimate scholarly metadata and is not an anonymity failure.
4. Every archive entry must be a normalized relative POSIX path with no drive,
   leading slash, `..`, duplicate, backslash, NUL, hidden/cache/temp component,
   or symlink semantics.
5. Text payloads must contain no Windows/POSIX absolute path, `Users/<name>`,
   local account, host name, Codex/chat transcript, project root, internal
   terminal, expected answer, prior score, correction history, or old review.
6. Allowed public network strings are limited to DOI/arXiv or general search
   instructions. They are not path leaks.
7. ZIP comments and member extra fields must not contain local identity or
   project-state data.
8. A sensitive hit that is not covered by an explicit scholarly-metadata rule
   is fatal; it may not be silently deleted after packaging.

