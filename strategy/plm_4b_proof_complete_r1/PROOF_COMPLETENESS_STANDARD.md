# Proof completeness standard

An obligation is `CLOSED` only by one of two mechanisms.

## Type A: self-contained proof

The submitted appendix contains the exact statement, assumptions, definitions,
parent lemmas, derivation, boundary cases, constant dependencies, and explicit
conclusion.  A calculation is not closed by a phrase such as `standard`,
`similarly`, `the exact second moment gives`, or `the certificate follows`.

## Type B: exact external theorem transfer

The appendix gives a real primary source, version, theorem or lemma number,
page/locator, full source assumptions, an exact object map, and a field-by-field
implication to the manuscript obligation.  A project file, historical terminal,
chat conclusion, or internal certificate is not a Type-B source.

## Recursive closure

Each parent statement expands until every leaf is either an elementary lemma
proved in the appendix or a valid Type-B transfer.  Undefined nodes such as
`branch theorem`, `empirical-process control`, `standard concentration`,
`mixture calculation`, `Borel implementation`, and `all-n closure` are `OPEN`.

## Completeness versus correctness

Compilation, tests, numerical checks, and agreement with internal proofs do not
alone prove a theorem.  They support source integrity and falsification.  The
formal proof must remain readable and checkable without access to the project
directory.

