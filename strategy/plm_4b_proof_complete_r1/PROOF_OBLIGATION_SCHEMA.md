# Proof obligation schema

Every row of `PROOF_OBLIGATION_MATRIX.md` contains:

1. Obligation ID;
2. manuscript theorem or lemma;
3. exact statement;
4. assumptions;
5. parent obligations;
6. current manuscript location;
7. internal authority files;
8. external source, if any;
9. discharge type A or B;
10. proof-completeness status;
11. boundary cases;
12. constant dependencies;
13. strongest reviewer attack;
14. final disposition.

The root nodes are E, I-upper, I-lower, and S.  I-upper recursively expands
through estimator definition, initial fits, empirical-process bounds,
calibration, O/R oracle inequalities, safe partition, fallback, selection,
measurability, fixed-pair uniformity, and Q1 lift.  I-lower expands through q,
P, O, ab, M, and deterministic assembly.  Every finite lower leaf separately
closes raw-law legality, classes, budgets, exact variance, envelopes, target
gap, common reference, likelihood ratios, Gram entries, mixture second moment,
TV, Le Cam expected-L1, caps, zeros, and all-n coverage.

Statuses are only `OPEN`, `CLOSED-A`, `CLOSED-B`, or `KILLED`.  A row cannot be
`CLOSED` solely because its internal authority was previously certified.

