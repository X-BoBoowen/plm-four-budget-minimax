# R2-G03 — Exposure Weighting versus Noncommuting Curvature

## Terminal audit result

**Disposition:** `CLOSED/KILL`

The exact finite algebra is standard affine-map composition.  After
per-component exposure is fixed, order first appears through the complete
affine commutator, not the Hessian commutator alone.  At three steps the cubic
terms are ordinary ordered products/BCH rewritings.  Existing reshuffling and
incremental-gradient work already supplies finite-epoch optimization bounds,
lower bounds, exact noncommutative least-squares dynamics and terminal-risk
consequences.  The mapped formulation has no observable bridge from a
predeclared quality score to curvature, affine bias and evaluation geometry, so
it predicts neither the sign nor the magnitude of an ML benefit.

Evidence labels are `PEER-REVIEWED FULL TEXT`, `PREPRINT FULL TEXT`, `EXACT
FINITE DERIVATION`, and `SEARCH NON-RESULT`.  The search non-result is not used
as novelty evidence.

## Operational definitions

For component `i`,

`f_i(x)=1/2 x^T H_i x-b_i^T x+c_i`,

`T_i^eta(x)=(I-eta H_i)x+eta b_i`.

In homogeneous coordinates let

`bar(x)=(x,1)`, `G_i=[[H_i,-b_i],[0,0]]`, so
`bar(T_i^eta)= (I-eta G_i)bar(x)`.

- global exposure: `E=sum_t eta_t`;
- per-component exposure: `E_i=sum_{t:i_t=i} eta_t`;
- predeclared quality-bin exposure:
  `E_B=sum_{i:q_i in B} E_i`;
- order: component word `(i_1,...,i_T)`;
- learning-rate schedule: full positional vector `(eta_1,...,eta_T)`;
- terminal risk: a fixed external quadratic
  `R(x)=1/2 x^T Qx-r^T x+c`, or another function supplied before comparison;
- matrix commutation: `[H_i,H_j]=0`;
- affine commutation: `[G_i,G_j]=0` for the named maps/step convention;
- observable quality: `q_i` fixed before the endpoint comparison from supplied
  metadata/data statistics, not terminal loss, endpoint gradient, curvature or
  the observed gain from the chosen order.

Matching global `E` is weaker than matching quality-bin exposure, which is
weaker than matching every `E_i`.  Comparing a reversed word while leaving
learning rates at their positions generally changes `E_i`; that comparison
does not isolate curvature order.

## Exact two-component algebra

For `i(alpha)` followed by `j(beta)`,

```
x_ij = [I-alpha H_i-beta H_j+alpha beta H_j H_i]x_0
       +alpha b_i+beta b_j-alpha beta H_j b_i.
```

### Component exposures preserved

Reverse the order while keeping `alpha` attached to component `i` and `beta`
to component `j`.  Then

```
x_ij-x_ji
 = alpha beta([H_j,H_i]x_0+H_i b_j-H_j b_i)
 = alpha beta [G_j,G_i] bar(x_0).
```

Full affine commutation requires both `[H_j,H_i]=0` and
`H_j b_i=H_i b_j`.  If all components share a common center `x_*` with
`b_i=H_i x_*`, matrix commutation is sufficient after centering.  Without that
restriction, matrix commutation is not sufficient.

### Positional learning-rate schedule preserved

Compare `i` then `j` with `j` then `i`, holding `alpha` at the first position
and `beta` at the second.  The exact difference is

```
(alpha-beta)(H_j-H_i)x_0
+alpha beta(H_j H_i-H_i H_j)x_0
+(alpha-beta)(b_i-b_j)
+alpha beta(H_i b_j-H_j b_i).
```

Equivalently in homogeneous coordinates it is a first-order exposure-mismatch
term plus `alpha beta [G_j,G_i]bar(x_0)`.  Thus a decaying LR combined with a
reversed curriculum does not isolate noncommutativity.

### Exact rational counterexample to a matrix-commutator characterization

Take one dimension, `H_1=H_2=1`, `b_1=0`, `b_2=1`, `x_0=0`, and use
`eta=1/2` once for each component.  Per-component exposure is identical and
all matrix commutators are zero, yet

`x_{1 then 2}=1/2`, while `x_{2 then 1}=1/4`.

For the predeclared risk `R(x)=1/2(x-1)^2`, the corresponding risks are `1/8`
and `9/32`, a difference `-5/32`.  All quantities are exact rationals.  This
answers the audit question: same scalar exposure and the same zero pairwise
**matrix**-commutator summary can yield different endpoints and risks because
the affine bias is missing.  If every pairwise **full affine** commutator is
zero, the maps commute and no order difference is possible.

## Exact three-component algebra

For `i(alpha)` then `j(beta)` then `k(gamma)`,

```
bar(x_3) = [I-alpha G_i-beta G_j-gamma G_k
            +alpha beta G_j G_i
            +alpha gamma G_k G_i
            +beta gamma G_k G_j
            -alpha beta gamma G_k G_j G_i]bar(x_0).
```

In ordinary coordinates the linear part is

```
I-alpha H_i-beta H_j-gamma H_k
+alpha beta H_j H_i+alpha gamma H_k H_i+beta gamma H_k H_j
-alpha beta gamma H_k H_j H_i,
```

and the affine part is

```
alpha b_i+beta b_j+gamma b_k
-alpha beta H_j b_i-alpha gamma H_k b_i-beta gamma H_k b_j
+alpha beta gamma H_k H_j b_i.
```

Against the reverse order with component exposures preserved,

```
Delta bar(x)
 = [alpha beta [G_j,G_i]
    +alpha gamma [G_k,G_i]
    +beta gamma [G_k,G_j]
    -alpha beta gamma(G_k G_j G_i-G_i G_j G_k)]bar(x_0).
```

The cubic difference is exactly

```
G_k G_j G_i-G_i G_j G_k
 = [G_k,G_j]G_i+G_j[G_k,G_i]+[G_j,G_i]G_k.
```

BCH or Magnus notation can rewrite these products through nested
commutators; it does not create a separate mechanism.  If all pairwise matrix
commutators vanish, all nested matrix commutators vanish and the matrix product
is permutation-invariant.  Affine bias can still create order dependence.  If
all pairwise full affine commutators vanish, every finite word is
permutation-invariant.  A norm or aggregate of pairwise commutators is weaker
than the list of commutators and cannot determine cubic ordered products.

For a fixed positional schedule `alpha,beta,gamma`, comparing `i,j,k` with
`k,j,i` also contains the first-order exposure term
`(gamma-alpha)(G_i-G_k)bar(x_0)`; it must not be called a commutator effect.

## Finite versus perturbative and asymptotic statements

The displayed products are exact at finite horizon.  With every `E_i` fixed,
the local order term begins at second degree and the three-step term reaches
third degree.  A BCH truncation is perturbative unless its remainder is
bounded.  In a stable `T` proportional to `1/eta` limit, local second-order
splitting error typically accumulates to first order in `eta`; symmetric or
palindromic orders may cancel a degree.  Random permutation averaging cancels
signed commutators but retains symmetrized products.  Consequently a
commutator norm alone does not characterize expected risk.

For endpoint displacement `delta`, terminal quadratic risk satisfies exactly

`R(x+delta)-R(x)=(Qx-r)^T delta+1/2 delta^T Q delta`.

No universal risk sign follows from a commutator.  For symmetric Hessians the
matrix commutator is skew-symmetric and `x^T[H_j,H_i]x=0`; affine terms or an
external `Q` can dominate.

## Theorem-level collision tables

### Luo et al. — scalar quality/LR interaction

**Source:** Kairong Luo et al., *How Learning Rate Decay Wastes Your Best Data
in Curriculum-Based LLM Pretraining*, ICLR 2026 Oral,
`PEER-REVIEWED FULL TEXT`; arXiv:2511.18903.  Inspected §2, §4 problem setup,
Theorem 4.1 and appendix proof at <https://arxiv.org/pdf/2511.18903>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | heterogeneous quadratic components plus `q_i` | identity-curvature 2-D quadratic plus LLM corpora and quality scorers | same scalar exposure story; no heterogeneous curvature |
| Observable information | predeclared quality and finite components | precomputed quality scores and training schedule | same quality interface empirically |
| Intervention | permute quality order/LR assignment | ascending, descending and uniform orders under LR schedules | exact curriculum/LR intervention |
| Quantifiers | finite boundary after matched `E_i` | schedule-specific theory and 1.5B/30B-token experiments | does not match per-component exposure |
| Assumptions | PSD heterogeneous `H_i` and fixed risk | identity curvature in theory; empirical quality labels | excludes noncommutation by construction |
| Conclusion | scalar versus affine-order boundary | LR decay attenuates late high-quality data; mitigation strategies | scalar half of contemplated synthesis occupied |
| Computational access | supplied quadratics | large training plus simple analytic model | full empirical claim is high compute |
| Theorem/lemma number | none proposed | Theorem 4.1 | explicit schedule bound |
| Residual difference | heterogeneous affine order under matched exposure | not analyzed | algebraic residue lacks quality/risk bridge |
| Why residual matters | predict curriculum design | source already gives design response for scalar mechanism | unlinked curvature term does not improve prediction |

### Lok, Sonthalia and Rebrova — exact noncommutative risk dynamics

**Source:** *Error Dynamics of Mini-batch Gradient Descent with Random
Reshuffling for Least Squares Regression*, ALT 2025, PMLR 272:736--770,
`PEER-REVIEWED FULL TEXT`.  Inspected equations (2.1)--(2.4), definitions
(3.1)--(3.3), Theorem 3.3, Corollary 3.5, Theorem 3.9 and Proposition 3.13 at
<https://arxiv.org/pdf/2406.03696>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | affine quadratic components | least-squares mini-batch Hessians and responses | direct affine-quadratic specialization |
| Observable information | all `H_i,b_i`, schedule and risk | all data batches, noise model, batch partition | comparable/full access |
| Intervention | compare orders at finite step | uniform random reshuffling and full-batch comparison | random rather than quality-deterministic order |
| Quantifiers | two/three finite components then class result | arbitrary batches/step sizes under stated range assumptions | substantially broader exact dynamics |
| Assumptions | PSD quadratics | least squares and range/stability conditions | natural specialization |
| Conclusion | characterize endpoint/risk order term | exact mean dynamics via noncommutative `Z`; finite and step-size-dependent limiting risk | order and risk consequences occupied |
| Computational access | exact rational matrices | full batch matrices | same mathematical access |
| Theorem/lemma number | none proposed | Theorems 3.3, 3.9; Corollary 3.5; Proposition 3.13 | exact full-text loci |
| Residual difference | ex-ante quality labels and within-word decay | neither is central | conjunction, not a new mathematical invariant |
| Why residual matters | quality-aware design | no sign follows without a quality-generator link | residual cannot support decision rule |

### Liu — finite-epoch reshuffling bounds

**Source:** Zijian Liu, *Random Reshuffling Dominates Stochastic Gradient
Descent*, COLT 2026, PMLR 336:4859--4882, `PEER-REVIEWED FULL TEXT`.
Inspected Assumptions 1--3, Algorithm 1, Theorem 1 and Corollary 1 at
<https://arxiv.org/pdf/2606.32005>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | finite quadratic sum | smooth convex finite sum | strictly broader function class |
| Observable information | components and schedule | stochastic gradients and generated permutations | standard optimizer access |
| Intervention | deterministic curricula/LR order | RR, SGD, shuffle-once and incremental variants | no ex-ante quality order |
| Quantifiers | finite horizon and possible asymptotic limit | any finite epoch count under reasonable step sizes | exact finite-epoch scope |
| Assumptions | PSD quadratics | convexity and component smoothness | comparable/weaker structurally |
| Conclusion | order mechanism/terminal risk | RR rate dominates matched SGD bound | generic convergence novelty occupied |
| Computational access | explicit matrices | first-order iterations | native standard model |
| Theorem/lemma number | none proposed | Theorem 1, Corollary 1; Algorithms/Examples 1--3 | full theorem loci |
| Residual difference | quality order and within-epoch LR decay | not supplied | application interface only |
| Why residual matters | predict curriculum sign | Liu provides no quality sign, and our algebra cannot either | residual is not a theorem identity |

### Nguyen, Phan and Kalagnanam — explicit second-order cancellation

**Source:** *Learning to Shuffle: Block Reshuffling and Reversal Schemes for
Stochastic Optimization*, 2026, arXiv:2604.00260, `PREPRINT FULL TEXT`.
Inspected equation (12), Lemma 3.5 equations (16)--(17), Theorems 3.6--3.7 and
Proposition 3.8 at <https://arxiv.org/html/2604.00260>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | affine components | smooth finite-sum epoch maps | broader local expansion |
| Observable information | full components and schedule | gradients/Hessians along epoch start | comparable local access |
| Intervention | reverse/permute | designed block reshuffling and reversal | direct order intervention |
| Quantifiers | exact finite two/three products | expansion with controlled orders and convergence results | perturbative/general |
| Assumptions | quadratics | smooth finite sums and step conditions | broader but local |
| Conclusion | identify commutator/nested terms | second-order Hessian-gradient order term; reversal averaging cancels to third order | mechanism directly occupied |
| Computational access | explicit algebra | first-/second-order analytic quantities | same theory level |
| Theorem/lemma number | none proposed | Eq. 12, Lemma 3.5, Theorems 3.6--3.7, Proposition 3.8 | direct loci |
| Residual difference | ex-ante quality and external terminal risk | not linked | missing interface rather than missing algebra |
| Why residual matters | curriculum interpretation | no assumption connects quality to the cancelled term | does not rescue paper floor |

### HaoChen and Sra — finite-epoch quadratic reshuffling

**Source:** *Random Shuffling Beats SGD after Finite Epochs*, ICML 2019,
PMLR 97:2624--2633, `PEER-REVIEWED FULL TEXT`.  Inspected §2.1, §3.1 and
Theorems 1--3 at <https://proceedings.mlr.press/v97/haochen19a.html>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | PSD quadratics | strongly convex quadratics and Hessian-Lipschitz extension | direct class overlap |
| Observable information | finite component matrices | stochastic component gradients | standard access |
| Intervention | order/LR assignment | fresh random reshuffling versus SGD | random, not quality order |
| Quantifiers | finite steps | explicit finite epochs, `n,T,kappa` | same horizon type |
| Assumptions | PSD and schedule | strong convexity/smoothness | stronger but standard |
| Conclusion | finite order effect | RR finite-epoch rate improvement | ordered Hessian products central |
| Computational access | matrix products | gradient oracle | comparable |
| Theorem/lemma number | none proposed | Theorems 1--3 | direct loci |
| Residual difference | quality/exposure decomposition | absent | label/interface only |
| Why residual matters | curriculum design | our formulation supplies no rate or sign beyond this theory | below paper floor |

### Safran and Shamir — lower bounds and noncommutative obstacle

**Source:** *How Good Is SGD with Random Shuffling?*, COLT 2020, PMLR
125:3250--3284, `PEER-REVIEWED FULL TEXT`.  Inspected Algorithms 1--4,
Assumption 1, Theorems 1--5 and discussion at
<https://proceedings.mlr.press/v125/safran20a.html>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | quadratic components | strongly convex smooth quadratics | direct overlap |
| Observable information | full matrices | gradient evaluations | our access is stronger |
| Intervention | deterministic/permuted order | RR, shuffle-once, fixed incremental order | main order families covered |
| Quantifiers | finite/asymptotic separated | finite rates/lower bounds and weighted outputs | stronger optimization scope |
| Assumptions | PSD | strong convexity/smoothness | standard specialization |
| Conclusion | commutation boundary | matching bounds and fixed-order limitations | broad order-effect theory occupied |
| Computational access | rational algebra | optimizer gradients | standard |
| Theorem/lemma number | none proposed | Theorems 1--5 | direct loci |
| Residual difference | quality and varying LR | not central | does not alter ordered-product obstacle |
| Why residual matters | ML-specific meaning | paper already identifies noncommutative matrix AM--GM obstruction | relabeling is insufficient |

### Recht and Ré; Lai and Lim — ordered-product foundation and failure

**Sources:** Recht and Ré, *Toward a Noncommutative Arithmetic-Geometric Mean
Inequality*, COLT 2012, `PEER-REVIEWED FULL TEXT`, inspected §2 equations
(8)--(9), §§3.1--3.2 and Appendix A at
<https://proceedings.mlr.press/v23/recht12.html>; Lai and Lim,
*Recht--Ré Noncommutative Arithmetic-Geometric Mean Conjecture Is False*, ICML
2020, `PEER-REVIEWED FULL TEXT`, inspected Conjecture 1, Theorems 1--2 and §3
at <https://proceedings.mlr.press/v119/lai20a.html>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | ordered affine products | ordered PSD matrix products | homogeneous-coordinate specialization adds bias |
| Observable information | all factors | all PSD factors | same algebraic access |
| Intervention | reorder factors | deterministic and symmetrized permutations | direct mapping |
| Quantifiers | two/three factors then possible class | general product inequalities; counterexamples at `m=n=5` | broader factor counts |
| Assumptions | Euler-gradient factors | PSD matrices/scalings | direct matrix core |
| Conclusion | compressed order characterization | conjectured control, deterministic-order gaps, then general conjecture false | warns against universal order dominance |
| Computational access | finite products | operator norms/products | identical core computation |
| Theorem/lemma number | none proposed | Recht--Ré Eqs. 8--9; Lai--Lim Theorems 1--2 | exact loci |
| Residual difference | affine bias and quality labels | bias not included | affine bias is elementary homogeneous-coordinate algebra |
| Why residual matters | curriculum consequence | quality remains unlinked, so no sign/design rule | no paper-level residual |

## Answers to the seven algebra-audit questions

1. The pairwise term is exactly the standard second-order affine
   commutator/BCH term after per-component exposure is fixed.
2. If every pairwise matrix commutator is zero, nested matrix commutators are
   zero; affine bias may remain.  If every full affine commutator is zero, no
   nested or finite-order difference remains.
3. Yes for a matrix-only or aggregate summary; the exact rational example
   above certifies it.  No when every pairwise full affine commutator vanishes.
4. The finite formulas are exact.  BCH truncations and small-step statements
   are perturbative; convergence-rate results have their own assumptions.
5. The full ordered product is the exact expression; Lok and the classical
   ordered-product literature already use the corresponding objects.
6. “Scalar exposure is insufficient” is an immediate consequence of affine
   noncommutation and is below the paper floor by itself.
7. No surviving ML consequence follows without a new observable assumption
   linking `q_i` to `(H_i,b_i,Q,r)`; adding it would be a second breakthrough.

## Fatal gates triggered

- the core effect is standard affine `AB != BA`;
- the commutator term is a direct BCH/ordered-product application;
- reshuffling/incremental-gradient results already occupy finite products,
  bounds, lower bounds, cancellation and risk;
- quality has no structural relationship to the algebraic generators;
- an exact general characterization is the full ordered product;
- small-step expansions add no new finite-time ML consequence;
- the record cannot explain an ICLR-level design implication beyond Luo et al.

## Reviewer-2 terminal attack

The paper would expand affine products, call the first-order positional-LR
confound “exposure,” and call the known second-order term “noncommuting
curvature.”  Luo already supplies quality times LR exposure, Nguyen supplies
the second-order Hessian-gradient term and reversal cancellation, and Lok
supplies exact noncommutative least-squares dynamics and risk.  Matrix
commutation does not even remove affine-bias effects, while the proposed
quality score has no assumption connecting it to curvature or evaluation risk.
The framework therefore predicts neither sign nor size.

`R2-G03` is closed under its original ID.  No discontinuity, alternative
invariant or replacement formulation is generated in this phase.
