# TB-1 Frozen Source-Object Schema

**Freeze time:** `2026-08-10T21:41:26.3418049+08:00`  
**Observation state:** no TB-1 external result observed.  
**Status:** `FROZEN — EXACTLY 12 SCIENTIFIC FIELDS`

## Administrative bibliographic identity

These fields do not count as scientific fields:

- Source Object ID: one of `TB1-S01`, `TB1-S02`, `TB1-S03`;
- title;
- complete ordered authors;
- venue/year;
- DOI, arXiv, OpenReview, and official URL when applicable;
- exact version/date;
- theorem/lemma number, page, and section;
- acquisition batch/query/result position;
- source text and Source Object byte hashes;
- freeze time and evidence-status labels.

## Exactly 12 scientific fields

1. **Source-supported ML phenomenon/claim.** The exact source claim, not a
   project-created motivation.
2. **Exact paper theorem identity.** Paper, theorem/lemma number, version, and
   the theorem's role.
3. **Original theorem fields.** Setting, model/data class, algorithm/learner,
   assumptions, quantifiers, native access, conclusion, probability/runtime/
   sample regime.
4. **ML-community consequence.** The concrete learner, scaling, robustness,
   or design regime changed by the conclusion.
5. **Unique assumption boundary.** One assumption or inseparable synonymous
   group, with source-local evidence that the boundary exists.
6. **Finite decision-changing representative obligation.** The smallest
   checkable mathematical statement and why it controls the global boundary;
   absent a representativeness argument, record that absence rather than invent
   one.
7. **One primary proof route.** One mechanism-level route only; no proof is
   executed.
8. **One hostile falsifier.** One same-interface falsification route only; no
   counterexample is searched or constructed.
9. **Closest-theorem collision targets.** Exact cited/follow-up/neighbor
   targets and comparison fields; search non-hit supplies no novelty credit.
10. **Failure-to-paper-floor fallback and minimal natural repair.** The
    strongest negative boundary that could remain meaningful and the weakest
    natural condition repairing it.
11. **Anticipated independent nonstandard breakthroughs.** Integer count with
    dependency explanation; uncertainty is explicit.
12. **Resource and oracle requirements.** Symbolic/CPU/GPU, planning,
    optimization, data, and experiment access; TB-1 execution budget is zero.

## Completeness and freeze rule

All 12 fields and administrative identity must be populated before simultaneous
freeze. Missing information prevents Source Object creation; it cannot be
patched during fatal screening. All theorem-extension language is
`SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED`.

## Amendment rule

No schema amendment is permitted. Only a transparent encoding or numbering
correction that leaves all field meanings identical may be appended with time
and observation state. File hash is recorded externally in `DECISION_LOG.md`.

