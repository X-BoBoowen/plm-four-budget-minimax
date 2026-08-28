# ANYTIME-GD-FORM-A0 formulation audit

## Frozen simultaneous formulation batch

### A. Exact source normalization and quantifier audit

For an infinite schedule
`eta=(eta_k)_{k in N} in (0,infinity)^N`, independent of the objective,
iterates, gradients and stopping horizon, let

\[
x_{k+1}=x_k-\eta_k\nabla f(x_k).
\]

Let `F_1(R^d)` be the differentiable convex functions with 1-Lipschitz
gradient and nonempty minimizer set `X_f^*`.  The exact current-source ratio is

\[
R_n(\eta)=
\sup_{d\in\mathbb N}\sup_{f\in\mathcal F_1(\mathbb R^d)}
\sup_{x^*\in X_f^*}\sup_{x_1\notin X_f^*}
\frac{f(x_{n+1})-f(x^*)}{\tfrac12\|x_1-x^*\|^2}.
\tag{N1}
\]

For general `L`, the source-invariant schedule is `eta_k/L` and the
dimensionless ratio is

\[
R_{n,L}(\eta/L)=
\sup\frac{f(x_{n+1})-f(x^*)}{\tfrac L2\|x_1-x^*\|^2}
=R_n(\eta).
\tag{N2}
\]

Define

\[
p_\star=\sup\left\{p\ge0:\exists\eta\in(0,\infty)^{\mathbb N},\ 
\sup_{n\ge1}n^pR_n(\eta)<\infty\right\}.
\tag{N3}
\]

This is exactly the supremum of exponents achieved by one fixed positive
non-adaptive infinite schedule with an every-horizon last-iterate `O(n^{-p})`
bound.  The hidden finite constant may depend on the schedule and `p`, but not
on `n,d,f,x^*,x_1`; scaling removes `L`.  The supremum need not be attained, so
`p_star=p` does not by itself assert an `O(n^{-p})` endpoint schedule.

For any fixed schedule, `R_n(eta) not=o(n^{-a})` means
`limsup_n n^a R_n(eta)>0`; it does not imply an all-large-`n`
`Omega(n^{-a})` bound.  Because the suprema in (N1) are inside each `n`, the
maximizing dimension, function, minimizer and initialization may depend on
`n` and on the schedule.  Tsai et al. in fact obtain their current obstruction
with a horizon-dependent family of univariate functions.  Conversely, every
upper bound must hold simultaneously for all dimensions and objectives at
every `n`.

Kornowski--Shamir index the initialization by `x_0` and horizon by `T`, Zhang
et al. use `x_0`/`x_T`, and Tsai et al. use `x_1`/`x_{n+1}`; the translation is
`T=n` with the same number of gradient updates.  A length-`n` schedule chosen
for that `n`, even if extendable after the fact, is non-anytime and does not
satisfy (N3).  Best iterate, averaging, signed/zero steps and adaptive rules are
outside (N1)--(N3).

The current source theorems therefore yield only

\[
q:=\frac{2\log_2(1+\sqrt2)}{1+\log_2(1+\sqrt2)}
\le p_\star\le\frac43.
\tag{N4}
\]

Zhang et al. establish attainment of the lower endpoint `q`.  Tsai et al.
prove that no schedule has `R_n=o(n^{-4/3})`; if a schedule attained an
every-horizon `O(n^{-p})` rate for any `p>4/3`, it would contradict that
theorem.  The theorem does not exclude endpoint `O(n^{-4/3})`.

### B. Batch manifest

All nonempty cards below were generated together before any card-specific
fatal screen, targeted collision comparison, feasibility judgment, derivation
sketch or selector decision.

| Slot | Batch ID | Status at freeze |
|---|---|---|
| F1 | `AGD-F1` | actual card; `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` |
| F2 | `AGD-F2` | actual card; `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` |
| F3 | none | empty at generation; no non-tautological, fully specified finite-to-infinite dual object could be stated without separately assuming a representation theorem and a value theorem |

No later card, replacement or F3 backfill is permitted.

## `AGD-F1` — constructive endpoint via ternary self-similar gluing

**Status:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

1. **Exact theorem statement.** Define `B_0=[]`,
   `M(B)=1+sum_{eta in B} eta`, and recursively, with
   `M_j=M(B_j)` and
   \[
   a_j=\frac{(3^{4/3}-3)M_j+2}{2},\qquad
   B_{j+1}=B_j\,\Vert[a_j]\Vert B_j\Vert[a_j]\Vert B_j.
   \tag{F1.1}
   \]
   Let `eta^F1` be the unique infinite sequence having every `B_j` as a
   prefix.  The proposed theorem is: there exists a universal finite `C` such
   that for every `n>=1`,
   \[
   R_n(\eta^{F1})\le C(n+1)^{-4/3}.
   \tag{F1.2}
   \]
2. **Source theorem delta.** It would attain the Tsai-permitted endpoint
   `4/3`, improving the current every-horizon exponent from `q` exactly to the
   lower-bound endpoint rather than by `epsilon`.
3. **Object/domain/codomain.** The object is the algebraic positive sequence
   (F1.1); it maps every source-legal `(d,f,x_1)` trajectory to its last
   iterate; the scalar output is the ratio (N1).
4. **Full quantifier order.** `exists eta^F1`, `exists C<infinity`, `for all
   n>=1`, `for all d`, `for all f in F_1(R^d)`, `for all x^* in X_f^*`, and
   `for all x_1 outside X_f^*`, inequality (F1.2) holds.  Neither the sequence
   nor `C` depends on the universally quantified objects.
5. **Assumptions.** Exactly (N1): positive predetermined steps, finite but
   unrestricted dimension, 1-smooth convex objective, attained minimum,
   last iterate.  General `L` follows only by (N2).
6. **Conclusion.** Endpoint anytime function-value acceleration
   `R_n=O(n^{-4/3})`; no claim about gradient norm, best iterate or a lower
   bound.
7. **Endpoint meaning.** (F1.1) gives `|B_j|=3^j-1` and
   `M(B_j)=3^{4j/3}=(|B_j|+1)^{4/3}` exactly.  The endpoint claim requires the
   same order at every prefix, not only these block ends.
8. **Unique central bridge.** A **ternary arbitrary-prefix gluing lemma**:
   there exist universal `beta,gamma,C>0` such that, for every prefix `h` of
   every `B_j`, every source trajectory obeys
   \[
   M(h)(f(x_{|h|+1})-f^*)
   +\beta M(h)^2\|\nabla f(x_{|h|+1})\|^2
   +\gamma\|x_{|h|+1}-x^*\|^2
   \le C\|x_1-x^*\|^2.
   \tag{F1.3}
   \]
9. **Downstream dependency graph.** (F1.3) -> elementary induction over the
   three prefix locations/two joins -> deterministic prefix-mass inequality
   `M(h)>=c(|h|+1)^{4/3}` -> (N1) and (F1.2).  No concentration or ML bridge
   remains.
10. **First nonstandard lemma.** Exactly (F1.3), including join prefixes.  A
    block-end primitive certificate is not the lemma.
11. **Representative finite/parametric obligation.** Reduce one normalized
    ternary composition cell, with symbolic `M>=1` and
    `a=((3^{4/3}-3)M+2)/2`, to the exact smooth-convex interpolation Gram
    inequalities and ask whether fixed `beta,gamma,C` certify all five prefix
    types.  This is a finite semialgebraic identity over
    `Q(3^{1/3})`, not a horizon grid.
12. **Exact positive certificate.** An explicit algebraic PEP-dual/SOS
    multiplier identity whose residual factors are nonnegative for every
    `M>=1` and every one-cell interpolation Gram matrix, with rationally
    isolated algebraic constants `beta,gamma,C`.
13. **Exact negative/falsifying certificate.** A finite list of algebraic
    interpolation triples satisfying the necessary-and-sufficient smooth-
    convex interpolation inequalities, and some algebraic `M>=1`, for which
    every proposed universal `(beta,gamma,C)` composition inequality fails.
    Solver non-hit is not negative evidence.
14. **Hostile countermodel.** A one-dimensional quadratic at a join or an
    asymmetric Huber function centered so that a record join overshoots and
    subsequent copies cannot repair the every-prefix loss.
15. **Relationship to Zhang 2025.** Zhang repeats binary silver blocks and
    uses primitive concatenation plus separate intermediate-gradient control;
    its optimized balance gives `q`.  F1 instead fixes a ternary mass law of
    exponent `4/3` and requires one composition potential to include every
    transient prefix.
16. **Relationship to Tsai 2026.** The target is not excluded by `not
    o(n^{-4/3})`.  Tsai's record-step necessary conditions are mandatory
    consistency tests for (F1.1), not part of the claimed proof.
17. **Stepsize-hedging/silver lineage.** The sequence is hierarchical but is
    not the silver binary recursion or a repetition of silver blocks; its two
    algebraic joins are chosen by exact mass scaling, not the silver `phi`
    join.
18. **Performance-estimation relationship.** Exact interpolation is used only
    to certify/falsify the local composition law.  Finite PEP performance is
    neither the theorem nor evidence of an anytime rate.
19. **Assumption-removal audit.** No stronger source assumption is allowed.
    Restricting dimension, objective family or prefixes kills the card; only
    rescaling from `L=1` is standard.
20. **Strongest Reviewer-2 rejection.** The explicit mass growth may be
    cosmetic: record join steps may violate Tsai's necessary `Theta(n^{2/3})`
    magnitude and cause an exact one-dimensional overshoot.
21. **ICLR contribution stack.** Explicit endpoint schedule + new arbitrary-
    prefix gluing potential + exact matching to the `4/3` obstruction + a
    sharp explanation of the horizon-free price.
22. **CPU/symbolic feasibility.** The one-cell interpolation/SOS obligation is
    algebraic and small enough for a future CPU probe, but no probe is
    authorized here.
23. **Theorem-drift prohibitions.** No `q+epsilon`, subsequence, complete block,
    known horizon, best iterate, averaging, signed steps, strong convexity or
    empirical PEP substitution.
24. **Exact kill conditions.** Kill on any source-interface mismatch, exact
    record-step/Huber/quadratic counterexample, failure of arbitrary-prefix
    closure, need for a separate transient-control bridge, direct collision,
    or only sub-endpoint performance.

## `AGD-F2` — sharp impossibility via a complete explicit lower-envelope

**Status:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

For a positive schedule write `S_n=sum_{k=1}^n eta_k`, `S_0=0`,

\[
Q_n(\eta)=\max_{\lambda\in[0,1]}
\lambda\prod_{k=1}^n(1-\lambda\eta_k)^2,
\tag{F2.1}
\]

and

\[
H_n(\eta)=\max_{\substack{1\le m\le n\\\eta_m>1}}
\frac{(\eta_m-1)^2}
{(1+S_{m-1})^2(1+2(S_n-S_m))},
\tag{F2.2}
\]

with the maximum over an empty set equal to zero.  Define the explicit
source-legal lower-certificate envelope

\[
B_n(\eta)=\max\left\{
\frac1{4(1+2S_n)},\ Q_n(\eta),\ H_n(\eta)
\right\}.
\tag{F2.3}
\]

The current source lemmas give `R_n(eta)>=B_n(eta)`.

1. **Exact theorem statement.** For every
   `eta in (0,infinity)^N`,
   \[
   \limsup_{n\to\infty}n^qB_n(\eta)>0,
   \tag{F2.4}
   \]
   and hence no positive predetermined schedule satisfies
   `R_n(eta)=o(n^{-q})`.  Equivalently, for each schedule there are
   `c_eta>0`, a strictly increasing `n_j`, and source-legal univariate
   objectives/initializations (allowed to depend on `eta,n_j`) whose ratios
   are at least `c_eta n_j^{-q}`.
2. **Source theorem delta.** It improves Tsai's exponent `4/3` obstruction
   exactly to `q`, matching Zhang's current `O(n^{-q})` upper theorem.
3. **Object/domain/codomain.** The structural object is the positive infinite
   schedule and its multiscale partial sums, quadratic residual polynomial and
   asymmetric-Huber overshoot envelope.  `B_n` maps it to a nonnegative scalar.
4. **Full quantifier order.** `for every eta`, `there exists c_eta>0` and an
   infinite horizon subsequence; at each selected horizon the worst-case
   univariate objective and initialization may depend on the schedule and
   horizon.  There is no common adversarial function claim and no all-large-
   `n` lower bound.
5. **Assumptions.** Exactly (N1); positive non-adaptive infinite schedules and
   source-legal 1-smooth convex interpolation adversaries.
6. **Conclusion.** Sharp exponent impossibility `not o(n^{-q})` for last-
   iterate function value.  Together with Zhang, this determines `p_star=q`
   and shows endpoint attainment on the constructive side.
7. **Endpoint meaning.** This closes the current exponent interval at its
   lower endpoint; it is not a constant refinement of the `4/3` proof.
8. **Unique central bridge.** A **multiscale completeness theorem for the
   explicit envelope** (F2.4): across infinitely many scales, a schedule cannot
   simultaneously evade slow cumulative mass, quadratic-polynomial residual
   and asymmetric-Huber overshoot.  The three regimes are outcomes of one
   scale-renormalized trichotomy, not three independently invented adversaries.
9. **Downstream dependency graph.** (F2.4) -> the already proved exact
   inequalities `R_n>=Q_n`, `R_n>=H_n`, and the partial-sum bound -> `limsup
   n^qR_n>0` -> Zhang upper bound -> `p_star=q`.  Only elementary quantifier
   conversion remains.
10. **First nonstandard lemma.** There are universal scale parameters
    `rho_0>1` and `kappa>0` such that every normalized schedule block entering
    a dyadic scale cell either contributes at least `kappa` to the normalized
    envelope `n^qB_n`, or maps to a next-scale block state with a strictly
    decreasing nonnegative defect; summing defects makes indefinite evasion
    impossible.  The state must consist only of scale-normalized `S`, the tail
    count function of steps, and the record-step pre/post mass ratios already
    present in (F2.1)--(F2.3).
11. **Representative finite/parametric obligation.** On the exact self-
    similar fixed-point cell containing both Zhang's repeated-silver block law
    and the Tsai-tight step-count examples, certify or refute the proposed
    one-cell defect inequality for all positive cell parameters after fixing
    scale.  Homogeneity removes horizon; the remaining object is a compact
    semialgebraic/polynomial-extremal problem with algebraic `q` encoded by
    `rho=1+sqrt(2)`.
12. **Exact positive certificate.** An exact interval/SOS or analytic
    factorization proving a uniform `kappa>0` one-cell envelope/defect
    inequality on the entire fixed-point cell, together with an exact check
    that the Zhang and Tsai boundary states are included.
13. **Exact negative/falsifying certificate.** An algebraic or rationally
    isolated fixed-point cell state satisfying every proposed normalized
    schedule constraint but with zero envelope contribution and nondecreasing
    defect.  Such a state kills the sole central lemma.  Search non-hit,
    floating point or a finite good schedule does not.
14. **Hostile countermodel.** A self-similar schedule whose mass lies between
    dyadic thresholds, whose record steps saturate Tsai Lemmas 2.2/3.1, and for
    which each of the three explicit lower bounds in (F2.3) is
    `o(n^{-q})` on the same scale sequence.
15. **Relationship to Zhang 2025.** Zhang supplies the matching constructive
    endpoint and a boundary state that any sharp trichotomy must not falsely
    exclude.  F2 changes no schedule and analyzes all schedules.
16. **Relationship to Tsai 2026.** (F2.1)--(F2.3) use Tsai's exact quadratic,
    partial-sum and asymmetric-Huber certificates.  The missing result is a
    genuinely multiscale completeness law at `q`; Tsai's one-record
    combination yields only `4/3`, and Lemma 2.2 is reported nearly tight in
    isolation.
17. **Stepsize-hedging/silver lineage.** Silver/repeated-silver schedules are
    extremal positive controls for the trichotomy, not adversaries and not
    modified algorithms.
18. **Performance-estimation relationship.** PEP may verify the explicit
    finite interpolation bounds or produce a falsifying tuple; a standard
    finite-horizon PEP optimum cannot establish (F2.4).
19. **Assumption-removal audit.** The card adds no bounded-step, basic-
    composable, periodic, fixed-dimensional or common-function restriction.
    Any such restriction kills source fidelity.
20. **Strongest Reviewer-2 rejection.** The “one-cell defect” may be an
    unproved finite-state compression of an arbitrary schedule; establishing
    that compression and then proving its inequality may be two independent
    breakthroughs disguised as one lemma.
21. **ICLR contribution stack.** Matching lower endpoint + all-schedule
    multiscale structure theorem + exact explanation of the anytime price +
    reuse of explicit source-legal adversaries.
22. **CPU/symbolic feasibility.** The fixed-point-cell falsifier is compatible
    with a later small exact symbolic/interval probe; no probe or solver is run
    here.
23. **Theorem-drift prohibitions.** No basic/composable schedules only,
    single-function lower bound requirement, all-large-`n` overclaim, gradient
    norm, signed/adaptive steps, non-anytime horizon or `4/3` repackaging.
24. **Exact kill conditions.** Kill if the state compression requires an
    independent representation theorem; the one-cell inequality fails on an
    included boundary state; the envelope is incomplete at exponent `q`; a
    same-interface theorem already proves it; or the strongest result remains
    above `q`/restricted to a schedule subclass.

## F3 slot tombstone at simultaneous freeze

No `AGD-F3` card was generated.  The exact PEP value of a finite prefix can be
defined, and projective finite-prefix feasibility sets can be written, but
neither supplies a non-tautological finite-to-infinite functional.  Every
attempt available at batch time required both (i) a new finite-state
completeness/compactness representation for arbitrary smooth-convex PEP
histories and (ii) an independent minimax/spectral-value evaluation.  Calling
the critical exponent of the original infinite problem `Val(Phi)` would only
rename `p_star`.  The slot is therefore empty rather than double-bridge or
circular.  It cannot be refilled this round.

<!-- FROZEN-SIMULTANEOUS-BATCH-END -->

## Post-freeze fatal-screen audit

Everything below was appended only after the simultaneous batch had been
frozen.  It does not alter a card, fill F3, or relax a gate.

### `AGD-F1` derivation sketch and fatal certificate

This is a source-formula consistency check, not a proof attempt or probe.
Write

\[
r=3^{4/3},\qquad N_j=|B_j|=3^j-1,\qquad M_j=M(B_j)=r^j.
\]

In the fixed infinite sequence, the step immediately following prefix `B_j`
has index

\[
m_j=N_j+1=3^j
\]

and value

\[
\eta_{m_j}=a_j=\frac{(r-3)M_j+2}{2}>1.
\]

At the horizon `n=m_j`, its pre-step partial sum and post-step tail are

\[
1+S_{m_j-1}=M_j,\qquad S_n-S_{m_j}=0.
\]

Tsai et al. Lemma 3.1 is one of the already imported source-exact lower
certificates and gives, for any positive schedule and any `m<=n` with
`eta_m>1`,

\[
R_n(\eta)\ge
\frac{(\eta_m-1)^2}
{(1+S_{m-1})^2(1+2(S_n-S_m))}.
\]

Substitution at `m=n=m_j` is exact:

\[
\eta_{m_j}-1=\frac{(r-3)M_j}{2},
\qquad
R_{3^j}(\eta^{F1})
\ge \frac{(r-3)^2}{4}>0
\quad\text{for every }j\ge0.
\tag{A1}
\]

Thus the proposed sequence fails even to have `R_n -> 0` along its record
join horizons, much less `O(n^{-4/3})`.  The adversary is the explicit
source-legal one-dimensional asymmetric-Huber construction used to prove
Lemma 3.1; all smoothness, convexity, minimizer and initialization conditions
are already certified by that lemma.  No numerical search, PEP run, or
unproved countermodel is involved.

**Fatal gates:** exact cheap counterexample; theorem false at the frozen
schedule; transient large-step growth destroys every-horizon convergence.

**Disposition:** `KILL AGD-F1 AT FORMULATION AUDIT`.

### `AGD-F2` derivation sketch and bridge audit

The outer target (F2.4) has a coherent source-native quantifier order: the
schedule is universal; the constant and divergent subsequence may depend on
the schedule; and the univariate adversary may depend on schedule and
horizon.  The exact inequalities `R_n>=B_n` also make the downstream
conversion standard if (F2.4) were proved.

The fatal problem is earlier.  The purported first lemma does not define:

1. the set called a normalized schedule block or dyadic scale cell;
2. the state map from an arbitrary positive finite prefix into that set;
3. the transition relation to a next-scale state;
4. the nonnegative defect as a function on the state;
5. the precise envelope contribution accumulated by a transition; or
6. the compact constraints on which an exact certificate would be checked.

Consequently the representative obligation cannot be instantiated.  There
is no finite list of variables and constraints to which the advertised
interval/SOS or analytic certificate can apply, and no negative state can be
validated as satisfying the absent transition constraints.  The statement
that homogeneity leaves a compact semialgebraic cell is an aspiration, not a
derived finite reduction.

More importantly, repairing the omission requires two logically independent
nonstandard results:

- a **representation/completeness theorem** proving that every arbitrary
  positive schedule can be compressed into the proposed finite state without
  losing the three-horizon envelope `B_n`; and
- a **value/Lyapunov theorem** proving a uniform positive defect decrease on
  every legal transition and deriving `limsup n^q B_n>0`.

Neither result is supplied by Tsai's counting/magnitude lemmas, which are
one-horizon inequalities and yield the `4/3` obstruction only after their
specific balance.  Neither is a standard consequence of finite-horizon PEP.
Calling both conclusions a “one-cell defect lemma” does not make them one
bridge.  This is exactly the card's own kill condition (“state compression
requires an independent representation theorem”) and fatal gates 6--8.

**Fatal gates:** first nonstandard lemma not formally stated; two independent
bridges; bounded obligation not shown representative of the infinite
all-schedule theorem; proposed negative certificate is not checkable on a
defined domain.

**Disposition:** `KILL AGD-F2 AT FORMULATION AUDIT`.

### F3 disposition

F3 was empty before all screens.  The tombstone correctly refuses to call the
finite-prefix PEP value a characterization: obtaining a projective
finite-state representation and evaluating its limiting minimax value would
be two independent breakthroughs.  Under the simultaneous-freeze rule, no
replacement or later backfill is permitted.

**Disposition:** `NO F3 FORMULATION GENERATED`.

## Dependency and one-bridge comparison

| Slot | Central object | First nonstandard obligation | What would remain | Audit |
|---|---|---|---|---|
| F1 | explicit ternary infinite sequence | arbitrary-prefix ternary potential | prefix induction and mass arithmetic | Structurally one bridge, but the target is exactly false by (A1) |
| F2 | all positive schedules and explicit envelope `B_n` | finite-state multiscale completeness plus defect descent | source lower bounds and quantifier conversion | Two independent bridges hidden in an undefined lemma |
| F3 | none | none | none | Empty rather than circular/double-bridge |

F1 and F2 are pairwise distinct research programs: F1 is a constructive
certificate for one explicit sequence, whereas F2 is an adversarial structure
theorem uniform over all sequences.  Their deaths are also independent.  F1
does not die because F2 is conjectured, and F2 does not survive because F1 is
false.

## Finite-obligation representativeness

- **F1:** the proposed one-cell interpolation obligation would have tested a
  meaningful gluing law, but it is dominated by the cheaper exact horizon
  certificate (A1).  No future probe can rescue the frozen theorem.
- **F2:** no actual finite obligation exists.  “The fixed-point cell containing
  Zhang and Tsai boundary states” has no declared variables, feasible set or
  transition law, so a bounded computation could neither prove nor falsify
  the arbitrary-schedule theorem.  A solver non-hit would be uninterpretable.
- **F3:** no card and therefore no obligation.

## Paper-floor and hostile Reviewer-2 audit

Had F1 been true under its exact quantifiers, its endpoint schedule,
arbitrary-prefix certificate and match to the `4/3` obstruction would have
cleared the stated ICLR theorem floor.  It is false for its frozen schedule.

Had F2 supplied a genuine single multiscale lemma with an exact finite
falsifier, the matching `q` lower endpoint and all-schedule structure theorem
would have cleared the floor.  The frozen card instead asks the project to
invent both a sufficient state representation and a sharp value theorem.
That is an unbounded research program, not a formulation ready for a
decision-changing probe.

The strongest Reviewer-2 objections are therefore terminal rather than
cosmetic:

1. F1's “mass scaling” confuses cumulative mass with stability; its record
   joins force the constant lower bound (A1).
2. F2 restates the desired global completeness as a defect mechanism without
   defining the mechanism's state space.
3. Finite PEP/composition results do not repair either failure because they
   reverse the required `exists schedule / for all horizons` quantifiers.
4. Literature non-collision is not evidence that the missing bridge exists.

## Selector result

No card reaches the lexicographic selector: F1 fails source-consistency/truth,
F2 fails the single-bridge and representative-finite-obligation gates, and F3
is empty.  Slot scarcity and the fact that S1 is the sole parent receive zero
weight.  The selected set is empty.

## Terminal scientific verdict

`NO FORMULATION CLEARS — CLOSE S1 PARENT WITHOUT REPLACEMENT`

This closes only the audited S1 parent under the current source-native
interface.  It does not prove that the mathematical open problem is solved,
does not alter DIMTRANS or prior lineage closures, and creates no Idea,
Program, theorem, probe, proof, experiment, abstract, or paper credit.
