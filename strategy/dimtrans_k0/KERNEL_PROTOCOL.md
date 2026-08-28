# DIMTRANS-K0 immutable result-blind kernel protocol

**Kernel:** `DIMTRANS-K0 — S_n-SYMMETRIC DIAGONAL-FAILURE FAMILY`

**Freeze time:** `2026-08-13T14:41:33.6305509+08:00`

**Observation state:** no DIMTRANS general algebra, symbolic/exact
exploration, program output, formula candidate, falsifier result, target
disposition or new literature search was observed before this protocol and its
two companion files were fixed.  The accepted A0 `(4,4)` certificate is an
inherited base case, not a DIMTRANS observation.  Substantive amendment is
forbidden.

## 1. Unique scientific question

Does the frozen two-level `S_n`-symmetric native mass/Gram family contain an
explicit exact infinite lower family proving

\[
\forall n\ge4,\qquad F(n,n)\ge1+c_n>
1+{1\over2n-1},
\]

or the same conclusion for all `n>=N` plus exact certificates for
`4<=n<N`?  No global exact value of `F(n,n)` is sought.

## 2. Frozen proof architecture

Only one primary route is authorized:

1. prove primal and dual `S_n` symmetrization, including the min-direction;
2. reduce every count to `(s,h)` and prove `h=s` minimizes fixed-`s` loss;
3. solve the resulting one-parameter orbit envelope;
4. if the dual signal is positive, construct a matching orbit-primal law;
5. prove exact normalization, PSD, every-orbit inequality, nonnegative primal
   weights and strict gap for all integers in the claimed range.

No asymmetric mass, alternate Gram family, category-splitting route, second
proof route, `F(3,4)`, exact global `F(4,4)` or full `d_c(n)` program may be
substituted.

## 3. Formula-discovery rule

Exact rational/symbolic exploration may cover `4<=n<=64` only to discover one
unified formula.  The selection priority is frozen lexicographically:

1. fewest primal orbit types;
2. continuity with the inherited `n=4` active orbits;
3. lowest algebraic degree;
4. if still tied, lexicographically smallest ordered active-orbit tuple.

Exactly one general formula candidate may be promoted.  The first promoted
candidate is immutable.  If the exact falsifier breaks it, the kernel must
enter Terminal C; a second candidate may not be tried.  Per-`n` witnesses
without a stable formula force Terminal B.

## 4. Frozen adversarial falsifier

Before any candidate is observed, the falsifier is fixed as follows.

- Replay every candidate formula exactly for all integers `4<=n<=256`.
- Check: `0<a_n<1/n`; `u_n,v_n>=0`; exact
  `tr(G_nM(p_n))=1`; every orbit loss `L_{n,s}>=c_n` for `0<=s<=n`;
  nonnegative primal orbit and single-count weights summing to one; exact
  moment eigenvalues on `A` and `B`; no additional subspace; exact primal/dual
  matching; strict `c_n>1/(2n-1)`; and exact recovery at `n=4` of
  `a=3/25`, `u=175/76`, `v=125/228`, `c=263/1824`, with active orbits
  `s=1,2` and totals `322/475,153/475`.
- Separately derive numerator/denominator sign conditions for arbitrary
  integer `n>=4` and prove them without finite enumeration.
- Expand the strict gap asymptotically and prove no sign change.

Finite checks can refute but never prove the infinite theorem.  Floating
arithmetic may be used for diagnostics only and cannot decide a strict sign.

## 5. Evidence hierarchy and budgets

1. exact symbolic/rational identities and sign proofs;
2. independently implemented exact finite replay;
3. floating diagnostics with residuals, carrying no theorem credit;
4. search non-hit or solver non-hit, carrying no evidence.

Budgets:

- formula discovery: integers `4..64`, one symmetric family, one candidate;
- exact adversarial replay: integers `4..256`;
- general proof: one orbit-envelope route only;
- new primary full texts: zero unless a Terminal-A-level mathematical signal
  has already been certified, then at most twelve dangerous texts;
- CPU/symbolic only.

## 6. Test-first and proof-audit rule

Any validation implementation begins with failing tests for known base cases,
invalid formulas, orbit reduction, residual output and rational-versus-float
agreement.  Every new exact function must be exercised by a test that was
observed failing before implementation.  Solver failure, timeout or program
failure is not mathematics.

Any Terminal A claim requires independent primal and dual derivations,
line-by-line proof audit, exact `n=4` replay, readable `n=5,6` instances,
all parameter boundaries, every-orbit inequalities, asymptotics, a likely
failure-point audit and Reviewer-2 attack.

## 7. Protection and no-drift rules

All PLANARSEL K0/K1/K2, DIMSEL-K0 and DIMSEL-INVEST-A0 files are read-only.
The bibliography's existing content is read-only absent a post-signal primary
source that genuinely requires an appended record.  No DIMSEL-K1, T1/T2
revival, category-splitting reopening, non-symmetric mass, second formula,
paper, abstract, Introduction, proof of a global exact `F(n,n)`, or automatic
Idea/Program promotion is authorized.

Formal progress stays `20% — ACTIVE SOURCE-DERIVED PRE-IDEA; DIAGONAL
STABILITY REFUTED AT (4,4)` throughout.  Only the PI may change it.

