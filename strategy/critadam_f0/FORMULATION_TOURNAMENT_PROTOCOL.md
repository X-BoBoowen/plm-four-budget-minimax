# CRITADAM-F0 Formulation Tournament Protocol

**Phase:** `CRITADAM-F0 — NATIVE RHO=2 ADAM FORMULATION TOURNAMENT`  
**PI closure accepted:** `ACCEPT TB1-S01 C0 KILL — FROZEN SOURCE-INTERFACE FORMULATION IS PERMANENTLY CLOSED`  
**Reset decision accepted:** `REJECT IMMEDIATE PROJECT-LEVEL SOURCE RESET — CURRENT BOTTLENECK IS NATIVE QUANTIFIER FORMULATION`  
**Semantic freeze time:** `2026-08-11T13:35:25.3954504+08:00`  
**Observation state:** C0's frozen evidence is known; no F0 formulation card,
gate judgment, pairwise judgment, tournament decision, or F0 terminal has been
written or evaluated; F0 external-query count is zero.  
**Canonical protocol SHA-256:** `D54B2423A3AEA77A4D43BF0A28C038E89A2E82A0F809FAE971B2F5E1B2BC4836`  
**Canonicalization rule:** replace the 64-hex value following
`Canonical protocol SHA-256:` by the literal `<SELF_HASH>`, encode the entire
file as UTF-8 without BOM, and compute SHA-256. The final byte hash and freeze
record must be appended to `DECISION_LOG.md` before common-interface or card
judgments.  
**Status:** `FROZEN BEFORE F0 FORMULATION JUDGMENT — NO RESULT-DRIVEN AMENDMENT`

## 1. Authority and lineage boundary

`TB1-S01` remains permanently closed, immutable, and zero-credit. CRITADAM-F0
is a new lineage: it begins from a native critical class and defines its own
algorithm information and parameter quantifiers. It may use C0's verified
facts, including the failure of the source cap and the adjacent GD theorem,
but may not repair, rename, cite no-collision as novelty, or continue the old
ID. No F0 result modifies any TB-1/C0 file.

The only permitted evidence is the ten PI-listed local authority files. New
web queries, citation calls, downloads, or literature additions are capped at
`0`. A survivor would require a separately authorized novelty/collision audit
before any novelty inference.

## 2. Common mathematical interface

### 2.1 Native objective class

For `d>=1`, `L0,L2,Delta>=0`, define `F2(L0,L2,Delta)` as pairs `(f,x1)` such
that:

1. `f:R^d->R` is finite, continuously differentiable, proper and closed
   (equivalently lower semicontinuous here), and `f_*:=inf_x f(x)>-infinity`;
2. `grad f` is locally absolutely continuous on line segments, so its
   classical Hessian exists almost everywhere and the linewise fundamental
   theorem is available;
3. globally almost everywhere,
   `||Hf(x)||_op <= L0 + L2||grad f(x)||_2^2`;
4. `f(x1)-f_* <= Delta`.

The learner is given the upper bound `Delta`, not the value of `f_*`. The
class and its degenerate faces `L0=0`, `L2=0`, `Delta=0`, and `d=1` must be
audited explicitly before any card is gated. Vertical objective scaling
`f -> c f`, `c>0`, must map

```text
(L0,L2,Delta,epsilon) -> (cL0,L2/c,cDelta,c epsilon),
```

so `kappa:=L2 Delta` is dimensionless and invariant. A candidate statement
that is not equivariant under this map fails G1.

### 2.2 Adam and oracle modes

All cards use the following bias-corrected coordinatewise recursion, with
conventional decay notation:

```text
m0=0, v0=0, x1 given,
mt=beta1 mt-1+(1-beta1)gt,
vt=beta2 vt-1+(1-beta2)gt^2,
mhat_t=mt/(1-beta1^t),
vhat_t=vt/(1-beta2^t),
x_{t+1}=x_t-eta_t mhat_t/(sqrt(vhat_t)+lambda_t).
```

Squares, square roots, and division are coordinatewise. Every card must fix
one of the following without mixing them:

- `D`: deterministic exact-gradient oracle `gt=grad f(xt)`;
- `S(sigma)`: fresh conditionally unbiased oracle with
  `E[gt|history]=grad f(xt)` and `||gt-grad f(xt)||_2<=sigma` almost surely.

For an upper theorem, `0<=beta1,beta2<1`, `eta_t>0`, and `lambda_t>0` are
precommitted constants or schedules. For lower statements, the quantified
parameter-rule family must be stated separately and exclude no-move rules.
The recursion must remain well-defined at all indices.

### 2.3 Information and complexity

Permitted known inputs are selected explicitly per card from
`(d,L0,L2,Delta,epsilon,delta,sigma,T)`. A causal adaptive parameter rule may
use only these values, the time index, and past observed gradients/iterates.
It may never use `f_*`, a realized or future gradient supremum, an unknown
basin, future gradients, a hidden line-search/planning oracle, or post-hoc
parameter selection.

The deterministic stationarity target is
`min_{1<=t<=T}||grad f(xt)||_2<=epsilon`; stochastic statements use a declared
expectation or probability quantifier and may instead bound the average
squared gradient. Complexity is the number of first-order oracle calls until
the declared target. Runtime is not claimed unless separately quantified.
No statement may contain `1/(2-rho)`, an unknown `G`, or a disguised bounded-
gradient assumption.

## 3. Exactly three fixed formulation IDs

The simultaneous slate contains exactly:

1. `CA-F01 — SMALL-kappa CRITICAL UPPER REGIME`;
2. `CA-F02 — CRITICAL PHASE-TRANSITION CHARACTERIZATION`;
3. `CA-F03 — ADAM–GD CRITICAL SEPARATION`.

No fourth card, replacement, refill, repaired version, suffix, or renamed
descendant may be created in F0. A card killed at a gate remains frozen and
dead under its original ID.

## 4. Frozen 25-field card schema

Every card must contain exactly these numbered fields, in this order:

1. ID
2. One-sentence research question
3. Exact objective class
4. Exact Adam variant
5. Oracle/noise model
6. Known quantities
7. Forbidden information
8. Parameter-rule quantifiers
9. Performance metric
10. Exact candidate Main Theorem
11. Structural lemma required
12. Lower/impossibility component
13. GD/other optimizer comparator
14. Role of `kappa=L2 Delta`
15. Scaling audit
16. Non-vacuity audit
17. Natural ML witness
18. Surprising consequence
19. Closest verified theorem
20. Material difference from closest theorem
21. Single positive proof kernel
22. Single hostile falsifier
23. Number of independent breakthroughs
24. Strongest Reviewer-2 rejection sentence
25. Preliminary disposition

Every candidate theorem is labeled
`ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` and uses explicit quantifiers.

## 5. Simultaneous card freeze

All three cards are written into the single file
`ideas/critadam_f0/FORMULATION_CARDS.md`. Before any G1--G5 judgment:

1. record one common freeze time;
2. replace its self-hash placeholder using the same canonicalization rule as
   this protocol;
3. compute its final byte SHA-256;
4. append both hashes and the zero-gate-judgment observation state to
   `DECISION_LOG.md`.

After that record, card text is immutable. A discovered fatal defect is a gate
failure, not permission to edit. Mechanical validators may count cards and
fields but may not generate, rank, prove, search, or repair content.

## 6. Ordered fatal gates

Each card is tested in order and stops at its first failure:

1. **G1 — Well-posedness:** objective, algorithm, parameters, oracle,
   probability, and complexity quantifiers are legal and scale-equivariant.
2. **G2 — Non-vacuity:** no zero step, known gradient cap, hidden oracle,
   empty regime, or unavailable parameter creates the result.
3. **G3 — Single-bridge feasibility:** at most one genuinely unknown central
   mechanism remains; two independent major breakthroughs are fatal.
4. **G4 — Nonstandardness / collision risk:** the result is not the old
   subcritical proof plus a small-gap clause, a mechanical optimizer swap, a
   generic Adam divergence restatement, or bounded-gradient theory in disguise.
5. **G5 — ICLR paper floor:** the strongest plausible theorem must change the
   understanding or design of Adam/generalized-smooth optimization; a pure
   technical boundary patch is fatal.

No subjective significance score can override a failed earlier gate.

## 7. Pairwise distinctness

Each pair is compared on scientific claim, quantifier structure, required
certificate, ML consequence, and failure mode. A pair passes only if at least
two axes are materially different. If two cards share the same central bridge
and differ only in presentation, the weaker card is killed or the tournament
returns null; cards may not be merged or rewritten.

## 8. Tournament and null rule

Only cards passing G1--G5 enter the tournament. At most one may survive.
Expected research value is judged without sunk cost using: probability that
the stated theorem package is true; probability that its one bridge suffices;
paper-floor value if true; informative value of its frozen negative branch;
and risk that a required later collision audit or natural-witness audit kills
it. Ease of proof is not the objective.

If no card passes, return the terminal determined below. If multiple cards
pass but none strictly dominates the null option and the other survivors on
paper-level value and single-bridge coherence, return null. A survivor receives
only eligibility for a separately authorized proof-probe *design*.

## 9. Permitted algebra and consistency checks

The only new mathematics permitted is formulation-legality algebra:

- rearrange `G^2 >= 6Delta(3L0+4L2G^2)` and distinguish its proof-sufficient
  constant from a scientific threshold;
- check the exact GD Theorem-5.4 regime using the already verified C0 record;
- perform the vertical-scaling and unit audit;
- inspect `L2->0`, `Delta->0`, zero noise, `d=1`, `beta1=0`, `lambda->0`, and
  horizon-dependent tuning for vacuity or ambiguity;
- test quantifier compatibility and no-move exclusions.

No theorem proof, proof-probe design, counterexample construction/search,
symbolic or numerical experiment, solver, code-based witness search, new
literature search, or novelty inference is permitted.

## 10. Terminal states

Exactly one terminal is legal:

1. `AUTHORITY OR PROTOCOL FAILURE — STOP`;
2. `NO WELL-POSED CRITICAL-ADAM FORMULATION — CLOSE CRITADAM-F0`;
3. `ALL FORMULATIONS FAIL ICLR PAPER FLOOR — RETURN TO PROJECT-LEVEL SOURCE RESET`;
4. `ONE NATIVE CRITICAL-ADAM FORMULATION SURVIVES — ELIGIBLE FOR SEPARATELY AUTHORIZED PROOF-PROBE DESIGN`.

Terminal 4 establishes no theorem truth, novelty, proof feasibility, Idea,
Program, scientific credit, or automatic probe authority.

## 11. Authorized files and amendment rule

Only the PI-listed nine F0 files plus `DECISION_LOG.md` and finally
`PROJECT_STATE.md` may be created or changed. `PROJECT_STATE.md` is the last
write; every later check is read-only. No proof, validation, experiment, Idea
Card, Program, abstract, paper, source, bibliography, or TB-1/C0 file may be
created or modified.

This protocol has no scientific amendment path. An authority/hash failure
terminates F0. A typo discovered after the protocol or card freeze is recorded
as a defect and evaluated under the frozen gates; it is not corrected in place.
