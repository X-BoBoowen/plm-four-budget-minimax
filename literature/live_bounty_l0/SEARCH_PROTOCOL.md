# LIVE-BOUNTY-L0 literature search protocol

Frozen at `2026-08-12T16:06:52.2592160+08:00`, before any post-source live-status
search or mathematical probe.

## Sources and cutoff

- LB1 authorities: Balcan–Pegden–Sharma (COLT 2026), Wang–Miao–Hu–Liu
  (arXiv:2608.01670), and only the minimum boundary-dispersion foundations needed
  for theorem comparison.
- LB2 authority: Nissim–Stemmer–Tsfadia (COLT 2026) and minimum quantitative
  approximate-private learning foundations.
- Public-evidence cutoff: `2026-08-12T23:59:59+08:00`.

## Query families

For each bounty: exact title, authors, arXiv/PMLR/OpenReview records, references
that cite the invited source, citations of the closest theorem, two formulation-
synonym families, backward theorem ancestors, 2025–2026 forward results, and the
nearest independent mathematical community.

LB1 synonyms include high-dimensional/multivariate dispersion, random
hypersurface small-ball or ball hitting, transition-boundary anti-concentration,
projective incidence, tube probability, and algorithm-configuration dispersion.

LB2 synonyms include approximate-private PAC sample complexity, finite concept
classes, private versus non-private separation, quantitative Littlestone/VC
bounds, probabilistic representations, and `Omega(log |C|)` private learning.

## Evidence and budget

Technical claims require primary full text and field-level theorem comparison.
At most twelve new primary full texts per bounty may be read. Duplicates, snippets,
abstract-only pages, failed endpoints, and search non-hits carry zero evidence and
do not count as a primary full text.

## Logging

`SEARCH_LOG.md` records query, time, result, access level, and evidence effect.
`SOURCE_LEDGER.md` records bibliographic identity, full-text status, theorem used,
and whether it consumes the bounty budget. `LB1_STATUS.md` and `LB2_STATUS.md`
must each use exactly one frozen legal status. `COLLISION_MATRIX.md` performs the
native-input/object/quantifier/assumption/conclusion comparison.

## Stop rules

Stop a bounty's search when a direct resolution is verified, twelve primary
full texts are consumed, or exact residual identification becomes impossible.
Search non-hit never establishes novelty or openness.

