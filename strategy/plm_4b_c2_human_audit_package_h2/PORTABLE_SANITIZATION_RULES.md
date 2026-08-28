# Portable Sanitization Rules

## Freeze Record

- Freeze time: `2026-08-24 19:06:35 +08:00`
- Status: `FROZEN MECHANICAL-TRANSFORMATION ALLOWLIST`

## Allowed Transformations

Only the following transformations may create a portable derivative:

- Replace the absolute project root with `<PROJECT_ROOT>`.
- Replace the absolute audit root with `<AUDIT_ROOT>`.
- Replace a Python executable path with `<PYTHON_EXECUTABLE>`.
- Replace an absolute TeX executable path with its command name or `<LATEX_EXECUTABLE>`.
- Replace a user directory, username, host name, cache directory, or temporary directory with a neutral placeholder.
- Rewrite a local-only execution command into an exactly equivalent placeholder-based command.
- Rewrite an intra-package link to an archive-relative path.
- Rename a staged handoff copy to a neutral recipient-facing filename without changing its bytes.

## Forbidden Transformations

No transformation may change, omit, summarize, correct, reinterpret, or reorder a theorem, lemma, equation, constant, assumption, quantifier, definition, source title, author, year, DOI/arXiv identifier, proof step, test computation, expected mathematical result, or scientific meaning.

If sensitive content cannot be removed by the allowlist, the affected package fails. A derivative must be labeled:

`PORTABLE EXTERNAL-HANDOFF DERIVATIVE — NOT AN AUTHORITATIVE PROJECT SOURCE`

## Provenance Requirement

For every derivative record:

`Source relative path | Source SHA-256 | Transformation rule IDs | Exact replacement count | Derivative relative path | Derivative SHA-256`

Any line-level substitution record must use only the source file hash, source line number, pattern category, neutral placeholder, and scientific-impact classification; it must not reproduce the original sensitive string.

## Scans

All five archives must be scanned for entry traversal, Windows/POSIX absolute paths, user/home/cache/temp paths, account or host identifiers, project identity, PDF metadata, chat content, and unintended role leakage. DOI, arXiv, and official source URLs are legitimate and must not be removed merely because they are absolute network URLs.

Blind archives additionally require zero internal-terminal/verdict, correction-history, old-score, expected-answer, and reference-stage hits. Reference archives may contain role-authorized internal evidence, but every such hit must be classified and the archives must remain closed.
