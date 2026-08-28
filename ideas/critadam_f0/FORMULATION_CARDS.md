# CRITADAM-F0 Simultaneously Frozen Formulation Cards

**Common freeze time:** `2026-08-11T13:42:21.3439373+08:00`  
**Gate-observation state:** no G1--G5 judgment, pairwise judgment, tournament
comparison, or F0 terminal has been made; F0 external-query count remains
zero.  
**Canonical card-slate SHA-256:** `ABB427757BA14F101D3E1F4FCA98D915E101B640A9A81C2AD22CD4937619230B`  
**Canonicalization rule:** replace the 64-hex value following
`Canonical card-slate SHA-256:` by the literal `<SELF_HASH>`, encode the full
file as UTF-8 without BOM, and compute SHA-256.  
**Status:** `THREE CARDS FROZEN SIMULTANEOUSLY — UNJUDGED — NO REPLACEMENT OR REPAIR`

Every candidate theorem below is `ASPIRATIONAL / UNPROVED / NOT
NOVELTY-AUDITED`. The constants are formulation choices, not inferred
theorems or estimates.

## CA-F01 — SMALL-kappa CRITICAL UPPER REGIME

### 1. ID

`CA-F01 — SMALL-kappa CRITICAL UPPER REGIME`.

### 2. One-sentence research question

Does a scale-invariant small-gap condition `kappa=L2Delta<=1/48` make native
critical Adam uniformly stationary without any unknown trajectory-gradient
cap?

### 3. Exact objective class

`(f,x1) in F2(L0,L2,Delta)` from the common interface, with `d>=1`,
`L0>0`, `L2,Delta>=0`, `L0Delta>0`, and `kappa<=1/48`. Degenerate
`Delta=0` is already stationary; `L0=0` is outside the nontrivial claim and
must not be handled by division.

### 4. Exact Adam variant

Bias-corrected coordinatewise Adam from the common interface with
`beta1=1/2`, `beta2=3/4`, constant `lambda=epsilon`, and constant

```text
L_A=3L0/(1-24kappa),
eta=epsilon/(64L_A)=epsilon(1-24kappa)/(192L0).
```

### 5. Oracle/noise model

Deterministic mode `D`: one exact gradient per iteration. No stochastic
extension is part of this card.

### 6. Known quantities

The rule knows `d,L0,L2,Delta,epsilon` and computes `kappa,L_A,eta,lambda,T`.
It is not given `f_*`.

### 7. Forbidden information

No realized/future gradient cap, `f_*`, basin, line search, Hessian,
projection, future gradient, or post-hoc tuning; no `rho` or
`1/(2-rho)` appears.

### 8. Parameter-rule quantifiers

The displayed rule is fixed before the first gradient. For every target
`0<epsilon<=sqrt(L0Delta)`, run exactly

```text
T_F01=ceil(2^16 d L_A Delta/epsilon^2)
```

iterations unless stationarity is detected earlier. `eta,lambda>0`; the rule
cannot choose a no-move branch.

### 9. Performance metric

`min_{1<=t<=T_F01}||grad f(xt)||_2<=epsilon`; query complexity equals
`T_F01`.

### 10. Exact candidate Main Theorem

`ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED:` For every integer `d>=1`,
every `L0>0`, `L2>=0`, `Delta>0` satisfying `L2Delta<=1/48`, every
`0<epsilon<=sqrt(L0Delta)`, and every `(f,x1) in F2(L0,L2,Delta)`, the exact
Adam rule in Fields 4 and 8 is well-defined and has an iterate
`t<=T_F01` with `||grad f(xt)||_2<=epsilon`.

### 11. Structural lemma required

An explicit-cap stopped-descent lemma showing that
`G_A^2=18Delta L0/(1-24kappa)` is a valid trajectory envelope for this
fixed Adam rule and that source-local remainder terms close without any
additional objective assumption.

### 12. Lower/impossibility component

No matching large-`kappa` lower theorem is claimed. The negative scientific
certificate is only a same-regime counterexample to the exact rule, which
would kill this upper-only formulation rather than create a boundary paper.

### 13. GD/other optimizer comparator

Ordinary smooth GD at `L2=0` and the C0 source Adam theorem for `rho<2` are
positive comparators. The verified `kappa>=10` constant-GD lower bound is too
far from this small regime to make the package matching.

### 14. Role of `kappa=L2Delta`

It is solely a sufficient admissibility condition for the explicit cap. The
card makes no sharp-threshold claim and assigns no special scientific meaning
to `1/48`.

### 15. Scaling audit

Under `f->cf`, `kappa` and `T_F01` are unchanged,
`L_A->cL_A`, `epsilon->c epsilon`, `lambda->c lambda`, and `eta` is unchanged
as a parameter-space length. The theorem is vertically scale-equivariant.

### 16. Non-vacuity audit

`eta>0`, `lambda>0`, and
`T_F01 eta >= (2^16/64)d Delta/epsilon`; nominal cumulative movement does not
vanish. The theorem is uniform over the whole declared class, not conditional
on a supplied gradient cap. The ordinary-smooth and `Delta=0` faces are not
counted as critical evidence.

### 17. Natural ML witness

None is verified within the frozen full-domain class that genuinely needs
quadratic gradient growth. Smooth neural/statistical losses lie in stronger
subclasses, while the closest log/self-concordant examples use a proper open
domain and cannot witness this exact card.

### 18. Surprising consequence

If true, a dimensionless initial-gap condition alone would regularize a
nominally critical curvature class for genuine momentum Adam without bounded
gradients.

### 19. Closest verified theorem

Li--Rakhlin--Jadbabaie Theorem 4.1 and Appendix Lemma E.5, as reconstructed in
C0.

### 20. Material difference from closest theorem

The theorem is natively quantified at `rho=2` and uses only an explicit known
small-`kappa` rule; it does not inherit the undefined `1/(2-rho)` predicate.
Its proof candidate nevertheless reuses exactly the source cap algebra.

### 21. Single positive proof kernel

Determine, without adding assumptions, whether substituting `G_A,L_A` into
the already verified stopped Adam inequalities makes every deterministic
pre-escape term close for the exact fixed rule. This is an obligation only,
not an authorized probe design or execution.

### 22. Single hostile falsifier

A one-dimensional full-domain `(f,x1) in F2` with `kappa<=1/48` for which the
exact frozen Adam rule fails to reach `epsilon`-stationarity by `T_F01`, with
all class and trajectory facts analytically certified.

### 23. Number of independent breakthroughs

Estimated `0` genuinely new central mechanisms if the source bookkeeping
transports; otherwise `1` cap-to-trajectory closure. This low novelty content
is itself a G4/G5 risk.

### 24. Strongest Reviewer-2 rejection sentence

“This is the old subcritical stopping proof with its absorption constant
rewritten as a small-initial-gap assumption, yielding only an upper bound on a
class with no verified native ML witness.”

### 25. Preliminary disposition

`FROZEN / UNJUDGED — apply G1--G5 only after the simultaneous slate hash is recorded.`

## CA-F02 — CRITICAL PHASE-TRANSITION CHARACTERIZATION

### 1. ID

`CA-F02 — CRITICAL PHASE-TRANSITION CHARACTERIZATION`.

### 2. One-sentence research question

Does `kappa=L2Delta` separate a uniformly easy Adam regime from a uniformly
hard regime for nondegenerate native Adam parameter rules?

### 3. Exact objective class

All `(f,x1) in F2(L0,L2,Delta)` with `d>=1`, `L0,L2,Delta>0`; define
`kappa=L2Delta` and fixed relative accuracy
`epsilon_theta=theta sqrt(L0Delta)` for `theta in (0,1/4]`.

### 4. Exact Adam variant

The upper branch uses bias-corrected Adam with `beta1=1/2`, `beta2=3/4`,
`lambda=epsilon_theta`, and
`eta=epsilon_theta(1-24kappa)/(192L0)`. The lower branch quantifies the same
recursion over the nondegenerate family in Field 8.

### 5. Oracle/noise model

Deterministic mode `D` only, for both upper and lower branches.

### 6. Known quantities

Every rule knows `d,L0,L2,Delta,theta` and its declared horizon. It observes
only past exact gradients and iterates.

### 7. Forbidden information

The common forbidden list applies, especially any gradient supremum, `f_*`,
post-hoc parameter choice, hidden domain/basin oracle, or choice of a lower-
bound witness after observing future rule randomness.

### 8. Parameter-rule quantifiers

For `B>=2` and `gamma in (0,1/4]`, let `A(B,gamma)` contain causal rules with
fixed `beta1,beta2 in [gamma,1-gamma]` and, at every time,

```text
epsilon_theta/(B L0) <= eta_t <= B epsilon_theta/L0,
epsilon_theta/B      <= lambda_t <= B epsilon_theta.
```

Schedules may depend on the declared horizon and past gradients but not future
information. The upper rule is fixed before data; the lower order is
`for every R in A(B,gamma), there exists a hard instance`.

### 9. Performance metric

The first time `||grad f(xt)||_2<=epsilon_theta`; failure by the horizon has
infinite truncated hitting time. Complexity is exact-gradient calls.

### 10. Exact candidate Main Theorem

`ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED:` There exist universal
`kappa_- in (0,1/24]`, `kappa_+>=10`, and `C,c>0` such that:

1. for every `d,L0,L2,Delta>0`, `theta in (0,1/4]`, and
   `(f,x1) in F2(L0,L2,Delta)` with `kappa<=kappa_-`, the fixed upper Adam rule
   reaches `epsilon_theta` within
   `ceil(C d/[theta^2(1-24kappa)])` calls;
2. for every fixed `B>=2` and `gamma in (0,1/4]`, there is
   `c_{B,gamma}>0` such that for every `kappa>=kappa_+` and every
   `R in A(B,gamma)`, some one-dimensional instance on the vertical scale
   orbit of `F2(L0,L2,Delta)` requires at least
   `exp(c_{B,gamma}kappa)` calls or never reaches `epsilon_theta`.

No claim is made for `kappa_-<kappa<kappa_+`. “Matching” means a constant-order
regime transition with polynomial small-side and exponential/infinite
large-side complexity, not equality of `1/24` and `10` or sharp constants.

### 11. Structural lemma required

A single scale-free escape/self-normalization dichotomy whose positive sign
gives a uniform Lyapunov envelope below `kappa_-` and whose negative sign
constructs a rule-uniform escaping/slow critical corridor above `kappa_+`.

### 12. Lower/impossibility component

Part 2 of Field 10 is mandatory. It excludes `eta=0` and arbitrarily large
denominators through `A(B,gamma)` and must not cite generic Adam divergence or
the GD hard instance without proving compatibility with Adam's moment state.

### 13. GD/other optimizer comparator

The verified GD Theorem 5.4 supplies exponential/infinite behavior for every
constant GD step when `kappa>=10`. It motivates `kappa_+` but does not prove
the Adam-family lower branch.

### 14. Role of `kappa=L2Delta`

`kappa` is claimed to index both sides of one phase diagram. The intermediate
gap and all constants remain explicit; `1/24` is not asserted sharp.

### 15. Scaling audit

`epsilon_theta`, `eta_t`, and `lambda_t` have the required units; the
membership of `A(B,gamma)`, both hitting times, and the two complexity forms
are invariant under `f->cf`.

### 16. Non-vacuity audit

The parameter family has positive lower and finite upper bounds on steps and
stabilizers. The upper branch uses positive movement, and the lower witness
cannot win solely through a frozen or infinitely damped algorithm. The family
restriction is nevertheless an assumption-realism risk.

### 17. Natural ML witness

No genuinely critical full-domain native ML loss is verified in C0. The
phase-transition story therefore currently rests on a broad mathematical
class and a prospective hard family, not an identified training loss.

### 18. Surprising consequence

A single dimensionless quantity would explain both when Adam normalization
controls critical curvature and when every nondegenerate native rule loses
that control.

### 19. Closest verified theorem

The source Adam upper for `rho<2` and Li--Qian--Tian--Rakhlin--Jadbabaie
Theorem 5.4 for constant-step GD at `rho=2`.

### 20. Material difference from closest theorem

No verified result gives an Adam upper and Adam-family lower on two sides of
one native `rho=2` control parameter. The GD theorem supplies only a different
optimizer's large-side evidence.

### 21. Single positive proof kernel

Establish the small-side half of the proposed dichotomy on a finite analytic
family that genuinely activates quadratic curvature while retaining the exact
upper rule. This is only a formulation-level obligation, not a probe design.

### 22. Single hostile falsifier

Either one small-`kappa` certified failure of the fixed upper rule or one
large-`kappa` rule in `A(B,gamma)` that provably avoids every proposed common
escape corridor; either would break the alleged single dichotomy.

### 23. Number of independent breakthroughs

Estimated `2`: a uniform small-side Adam Lyapunov/self-normalization theorem
and a rule-uniform large-side Adam hard family. The GD lower bound does not
remove the second obligation.

### 24. Strongest Reviewer-2 rejection sentence

“The advertised phase transition is two unrelated papers stapled together:
source-style small-gap sufficiency and a wholly new universal Adam lower
bound over an author-chosen parameter family.”

### 25. Preliminary disposition

`FROZEN / UNJUDGED — apply G1--G5 only after the simultaneous slate hash is recorded.`

## CA-F03 — ADAM–GD CRITICAL SEPARATION

### 1. ID

`CA-F03 — ADAM–GD CRITICAL SEPARATION`.

### 2. One-sentence research question

Can one explicit native Adam rule achieve polynomial critical-class
stationarity complexity where the verified same-class constant-step GD family
has exponential-or-infinite worst-case complexity?

### 3. Exact objective class

All `(f,x1) in F2(L0,L2,Delta)` with `d>=1`, `L0,L2,Delta>0` and arbitrary
`kappa=L2Delta`; the separation is evaluated on the `kappa>=10` scale-orbit
where the verified GD lower bound applies.

### 4. Exact Adam variant

Bias-corrected coordinatewise Adam with genuine fixed decays
`beta1=9/10`, `beta2=999/1000`, fixed `lambda=epsilon`, and the precommitted
horizon-dependent schedule

```text
eta_t = epsilon/[64 L0(1+kappa)sqrt(t)].
```

### 5. Oracle/noise model

Deterministic mode `D`, exactly matching the comparator's exact first-order
access. No stochastic or runtime claim is included.

### 6. Known quantities

Adam knows `d,L0,L2,Delta,epsilon` and computes `kappa`; it does not know the
specific hard instance in advance beyond its observed gradients.

### 7. Forbidden information

No `f_*`, gradient supremum, Hessian, basin, line search, future gradient,
hard-instance label, post-hoc choice, or hidden coordinatewise smoothness/PL/
function-value curvature information.

### 8. Parameter-rule quantifiers

The displayed rule is fixed before `g1`. For every
`0<epsilon<=sqrt(L0Delta)`, declare

```text
R=max{1,L0Delta/epsilon^2},
T_F03=ceil(2^20 d^2(1+kappa)^4 R^2).
```

Run the exact schedule for at most `T_F03` oracle calls. All steps and
stabilizers are positive and use only known scale-covariant quantities.

### 9. Performance metric

`min_{1<=t<=T_F03}||grad f(xt)||_2<=epsilon`. The separation metric is
polynomial versus exponential-or-infinite worst-case first-order query
complexity as a function of invariant `kappa`, on a common accuracy scale.

### 10. Exact candidate Main Theorem

`ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED:` For every `d>=1`,
`L0,L2,Delta>0`, `0<epsilon<=sqrt(L0Delta)`, and every
`(f,x1) in F2(L0,L2,Delta)`, the Adam rule in Fields 4 and 8 reaches an
`epsilon`-stationary iterate by `T_F03`. Consequently, on every vertical
scale-orbit of the verified Theorem-5.4 hard family with `kappa>=10`, this
Adam rule has complexity polynomial in `(d,kappa,L0Delta/epsilon^2)`, whereas
every constant-step GD choice has some same-class instance that fails or
requires at least `exp(kappa/8)/6` calls at the corresponding scaled accuracy.

### 11. Structural lemma required

A history-observable self-normalized energy inequality that replaces any
global gradient cap: the EMA denominator and decaying step must jointly bound
critical curvature accumulation and yield a polynomial trajectory envelope
from `(L0,L2,Delta)` alone.

### 12. Lower/impossibility component

The paper package reuses the already verified constant-step GD lower bound;
no new Adam lower theorem is claimed. A negative certificate for this card is
a same-class failure of the exact Adam rule, which kills the proposed
separation rather than automatically proving that all Adam inherits the GD
barrier.

### 13. GD/other optimizer comparator

Comparator: deterministic constant-step GD with the same initial point,
objective class, exact-gradient query budget, and scaled stationarity target,
quantified exactly as in the verified Theorem 5.4. Variable-step GD and
line-search GD are not claimed hard.

### 14. Role of `kappa=L2Delta`

`kappa` controls the proposed Adam polynomial and the verified GD exponential
lower bound while remaining invariant under objective scaling. No sharp Adam
threshold is claimed.

### 15. Scaling audit

Under `f->cf`, `R,kappa,T_F03,beta1,beta2,eta_t` are unchanged,
`epsilon,lambda,L0,Delta` scale by `c,c,c,c`, respectively, and the iterate
sequence is identical. The polynomial/exponential comparison is invariant.

### 16. Non-vacuity audit

`eta_t,lambda>0`; the cumulative nominal step is at least
`epsilon sqrt(T_F03)/[64L0(1+kappa)]`, which grows polynomially with the
declared horizon. The guarantee is uniform over the class and supplies no
gradient cap or extra structure. The rate is deliberately loose rather than
obtained by vanishing movement.

### 17. Natural ML witness

No verified full-domain ML loss is known from the frozen ledger to require
the quadratic regime. The only certified separating instances on the lower
side are the companion theorem's constructed GD-hard objectives; this is the
largest current paper-floor risk.

### 18. Surprising consequence

Coordinatewise EMA normalization would change the exponential critical
complexity barrier of constant-step GD into a polynomial one without PL,
bounded gradients, coordinatewise smoothness, or function-value curvature.

### 19. Closest verified theorem

Li--Qian--Tian--Rakhlin--Jadbabaie Theorem 5.4 for the GD lower side and
Li--Rakhlin--Jadbabaie Theorem 4.1 for subcritical Adam upper methodology.

### 20. Material difference from closest theorem

Neither verified theorem supplies a native critical Adam upper. The proposed
result would compare algorithms on the same critical class and access model,
instead of transferring a GD proof or adding an auxiliary geometry.

### 21. Single positive proof kernel

Decide whether the exact EMA-weighted energy for the frozen schedule controls
the maximum critical curvature expenditure by a polynomial in `kappa` without
an external cap. This is the sole proposed new bridge and is not designed or
executed in F0.

### 22. Single hostile falsifier

A one-dimensional full-domain objective on the vertical scale-orbit of the
critical class for which the exact frozen Adam schedule has exponential
hitting time, leaves every polynomial energy envelope, or cycles away from
the target, with failure attributable to critical curvature rather than a
generic zero-denominator or no-move pathology.

### 23. Number of independent breakthroughs

Estimated `1`: the Adam-specific self-normalized critical energy inequality.
The GD lower half is already source-verified; concentration, runtime, and a
universal Adam lower are not part of this card.

### 24. Strongest Reviewer-2 rejection sentence

“The claimed separation compares a conjectural specially tuned Adam schedule
only against constant-step GD on engineered objectives, with no verified
critical ML loss and no evidence that the EMA energy can beat the known
escape barrier.”

### 25. Preliminary disposition

`FROZEN / UNJUDGED — apply G1--G5 only after the simultaneous slate hash is recorded.`
