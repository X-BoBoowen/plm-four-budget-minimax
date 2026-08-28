# PLM-4B Master-R1 Search Protocol

Freeze time: `2026-08-14T20:20:53.6568063+08:00`.

Status: `FROZEN BEFORE FRESH QUERY OR CURRENT-VERSION OBSERVATION`.

## Search date and sources

Cutoff is the execution date, 2026-08-14. Use primary full text and official
records: arXiv version history/PDF, OpenReview, PMLR, journal/publisher pages,
Crossref/DOI metadata, and official conference pages. Search engines are
discovery tools only.

## Mandatory current-version targets

- Gu--Yin--Cai--Fan, arXiv:2606.06368, every public version;
- TAME / Gu, arXiv:2607.21541, every public version;
- Jin--Syrgkanis, arXiv:2512.17341, current version;
- Jin--Mackey--Syrgkanis, arXiv:2507.02275, current version and OpenReview;
- Yu--Mukherjee--Banerjee--Ritov functional undersmoothing, current
  OpenReview/proceedings version;
- current primary records adjacent to black-box semiparametric estimation,
  structure-agnostic lower bounds, and calibrated/local editing.

## Collision query families

Search exact formulas and synonyms:

- `"t(a wedge t)"`, `"s(b wedge s)"`, `min(a,t)`, `min(b,s)`;
- four-budget / approximation-complexity / class-tailored black-box PLM;
- matching minimax partial linear / structure-agnostic coefficient;
- local editing / TAME / adversarial moment calibration;
- capacity saturation / cross-nuisance interaction / stochastic radius.

For every near hit, compare target, native learner input, observation model,
budget meanings, quantifier order, assumptions, loss, theorem conclusion,
and whether a routine reduction exists.

## Coverage search families

Run targeted primary-source searches for each of the eleven frozen lineages.
Prefer foundational results and the closest current theorem over surveys.
Record inspected theorem/section locators, not only titles and abstracts.

## Reference verification

For every citation entering R1, verify title, ordered authors, year,
venue/version, volume/issue/pages where applicable, DOI, official/arXiv/
OpenReview/PMLR URL, theorem locator, and exact manuscript claim. Assign one
of `VERIFIED`, `WARNING`, `NEEDS FIX`, or `UNVERIFIABLE`.

## Stop rules

- Direct/routine collision: stop prose work and select Terminal B.
- Critical source inaccessible after primary-record and DOI/title fallbacks:
  retain `UNVERIFIABLE`; Terminal A is unavailable if the source supports a
  key claim.
- Search non-hit is recorded only as a bounded audit result.
