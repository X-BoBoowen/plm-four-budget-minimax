# Frozen Hostile Falsifier

Status: `ONE FALSIFIER ONLY; FROZEN AT 2026-08-23T21:59:00.7059335+08:00`.

Independently from the primary checker, the falsifier must:

1. rebuild the three treatment probabilities and all six outcome atoms from
   the original conditional definitions;
2. check normalization, strict positivity, treatment mean, exact variance,
   PLM moments, envelopes, target separation and the common reference;
3. reconstruct both public classes before any label and check exact truth
   membership, sizes, finite Borel representation and the two normalized
   stochastic-budget inequalities;
4. inspect `s=0`, `t=0`, `s=t`, `s<<t`, `t<<s`, `s=t=1`, `n=1,15,16`, and
   rational strict-interior points approaching both variance boundaries;
5. deliberately corrupt `Delta`, make a label-dependent public class, and
   break coordinate pairing; each corruption must be detected;
6. give a learner full public-dictionary access and attempt correlation-based
   coordinate/sign recovery. Any empirical non-recovery is heuristic only;
   the analytic mixture bound must still cover every Borel learner;
7. report exact rational/symbolic checks separately from any floating-point
   diagnostics and identify the first failed frozen constraint.

A program failure, timeout, estimator-attack failure or search non-hit is not
evidence for mathematical infeasibility or truth.
