# PLM-4B-UPPER-R1 Final Decision

Decision date: `2026-08-14`.

## PI state honored

The Formal Idea
`Capacity-Truncated Cross-Interactions in Black-Box Semiparametric Estimation`
remains approved at `55%`. R1 tests the separately conditional Program gate;
it does not revisit the K2 lower proofs.

## Source verdict

Both controlling papers remain current public arXiv v1 sources. Appendix
Theorem A.1 states the global A/D minimax upper. TAME Theorem 3.1 states the
nonasymptotic O/R oracle inequalities. TAME Corollary 3.2 remains
consistency-only. The TAME v1 package contains no proof of generic Theorem 3.1
despite pointing to an explicit-`lambda` proof, and the Appendix v1 package
does not spell out its global estimator-level branch.

## Positive R1 results

- Exact Appendix-to-HCS threshold embedding.
- Conditional initial-fit rate with confidence parameter displayed.
- No unavoidable linear `a sqrt(log n/n)` or mirror leakage.
- Conditional statement-level reductions
  `E|hat_theta_O-beta|<=C(q+T_mu)` and
  `E|hat_theta_R-beta|<=C(q+T_pi)`.
- Factor-two total-error selection between O and R.
- Independent expected-L1 tail-integration lemma.

## Decisive failure

The frozen four-candidate rule uniquely selects D on the rational singleton
family

\[
(a,s,b,t)=(n^{-1/4},0,1/2,0),
\]

with `G_mu=F_mu={0}`, `F_pi={1}`, `G_pi={4/3}` and
`P(T=0)=1/4`, `P(T=4/3)=3/4`, `Y=T`, `beta0=1`.

Every D numerator and denominator summand is exactly zero. The frozen lower
denominator truncation returns zero, so the loss is one for every sample,
whereas

\[
L_\star=n^{-1/2}+\tfrac12n^{-1/4}\to0.
\]

This is a certified failure of G4 and all downstream global/minimax gates.
It is independent of source proof gaps and measurable-selection conventions.

The audit also finds that the frozen A cap `M=18` is not source-certified:
the Appendix observable bounds imply a uniform residual constant up to `15`,
whereas the source SADE theorem asks for `M>=2c^2`. This independent mismatch
reinforces, but is not needed for, Terminal C.

## Review synthesis

All three reviews withhold theorem promotion. The empirical-process emphasis
finds the HCS rate bridge plausible but the arbitrary-class measurable
interface missing. The TAME emphasis accepts only a statement-level O/R
reduction because the promised generic proof is absent. The minimax emphasis
identifies the singleton class pair as a direct failure of the proposed
witness estimator, while explicitly declining to call it a counterexample to
the minimax characterization itself.

## Scope

K2 O/P/unified lower laws and its algebra remain validated. The prior K2
global-upper proof claim is superseded as unsupported. R1 does not prove that
the four-budget characterization is false; a denominator-safe deterministic
selector might repair the issue, but changing the frozen branch is not
authorized in this phase. No Program, proof successor, new estimator lineage,
experiment, abstract, manuscript, or paper is authorized.

## Single terminal

`UPPER REDUCTION FAILS AT BRANCH SELECTION OR HCS INTERFACE`

This is Terminal C under the frozen rules.

## Controlling state

`55% — FORMAL IDEA APPROVED; GLOBAL LOWER LAW VALIDATED; MATCHING PROGRAM AWAITS PUBLICATION-GRADE UPPER REDUCTION`.

Program count remains `0`. Active bounded proof/audit count returns to `0`
after R1 closure.

## Exact next PI decision requested

Whether to retain the approved Formal Idea at 55% and separately authorize a
new, pre-frozen denominator-safe global selector/source-completion phase. This
request does not itself authorize that phase, a new estimator idea,
experiment, manuscript, or paper.
