# Phase 2R7 Source-Model Fidelity Audit

This file is S1 evidence. It precedes branch generation. All citations refer to the frozen full-source versions in `SYNTHESIS_PROTOCOL.md`.

## R7-G01 — central learning–unlearning

### Field reconstruction

| Field | Source definition | Frontier-card interpretation | Match? | Consequence |
|---|---|---|---|---|
| Data object | A worst-case finite sequence/multiset `D in (X x {0,1})*`; no input distribution is part of the learning task (Def. 2.1–2.3). Proofs may use hard distributions. | Finite labeled dataset. | Partial | Remove language suggesting an average-case dataset model. The task quantifies over every `D` and deletion subset. |
| Learning task | `f: Z* -> 2^W`; `Learn(D)` must output an element of `f(D)` and auxiliary state. The main task is binary realizability testing; ERM is separate. | Exact realizability/ERM treated almost interchangeably. | No | Freeze realizability testing only. ERM appears only as a separately audited lower-bound lift in Appendix G, not as an automatic positive equivalence. |
| `Learn` | May be randomized. Returns both a task solution and `aux(D)`. Its solution marginal is `P_D`. | Implicit deterministic learner/state. | No | Exactness cannot be written as deterministic correctness unless an individual branch explicitly proves a deterministic construction. |
| `Unlearn` | Input is the actual deleted labeled subdataset `D_I` and `aux(D)`; output lies in `W`. It does not receive `D\D_I`, the full original dataset, or a retraining oracle. | “Later identities of points to delete,” with ambiguity about labels/records. | Repair | Freeze exposure of the complete deleted tuples, including labels and multiplicity/indices needed to identify the submultiset. This is native information, not a ticket. |
| Central state | One auxiliary bit string produced by `Learn`; no client-side state. | Central retained state. | Yes after clarification | Per-sample tickets remain forbidden. |
| Ticketed state | Def. 2.4 additionally gives per-example tickets; Theorem 4.5 is in this stronger interface. | Correctly marked adjacent, but occasionally used as positive evidence. | Partial | Ticketed constructions cannot discharge any central upper branch. |
| General correctness | For all `W' subseteq W`, `Pr[Unlearn(D_I,aux(D)) in W'] <= exp(epsilon) P_{D\D_I}(W') + delta`; probability is over the retained randomized state and unlearner randomness. This is one-sided approximate distribution comparison. | “Exact correctness.” | No | The general `(epsilon,delta)` model must not be rewritten as deterministic exact output. |
| Exact convention | `(0,0)` makes the unlearning output distribution equal to the retraining solution distribution (the reverse inequality follows by applying the inequality to complements). This still need not make either algorithm deterministic. | Exact post-deletion answer. | Repair | The unique G01 synthesis setting is exact `(0,0)` **distributional equality**, not deterministic correctness. A deterministic scheme is a permitted stronger construction, not the definition. |
| Dataset/deletion quantifiers | Every dataset and every `I subseteq [n]`; arbitrary deletion size in the main model. | Arbitrary deletions. | Yes | Bounded-deletion results cannot substitute for the target. |
| Storage | `s(n)` is a worst-case upper bound on bit length of `aux(D)` for every dataset of size at most `n`; not expected memory. | Worst-case retained bits, but some frontier wording invoked expectations. | Repair | All G01 branches use worst-case auxiliary bits. Expectations inside a lower-bound proof do not change the model. |
| Theorem 4.3 | For constant `epsilon in [0,1]`, `delta in [0,1/2)`, every central LU scheme for realizability testing needs `Omega(min{n,e(H)})` worst-case bits (constant depends on `delta`). | Eluder lower, sometimes described with an extra `log n`. | No on rate wording | Use the formal displayed theorem: `Omega(min{n,e(H)})`. The prose line later saying `Omega(e(H) log n)` is not the theorem statement and is not imported. |
| Theorem 4.5 | Deterministic `(0,0)` **ticketed** realizability scheme under finite star number, ticket size `O(s(H) log|Z| log n)`, central state one bit. | Star/eluder positive neighbor. | Partial | It is only a stronger-access comparison and cannot be composed into a central upper. |
| Appendix D, Theorem D.3 | If a central `(0,0)` LU scheme has space `s(n)`, there is a version-space compression using `s(e(H)+2m(H)+1)` bits, where `m(H)` is minimum identification-set size. | “Version-space compression is necessary” without qualifications. | No | Necessity is exact-only and carries the `m(H)`/sample-size evaluation. It does not already characterize central memory by eluder dimension. |
| Appendix G | Defines ERM separately; gives ticketed ERM uppers on realizable data and white-box transfers of realizability **lower-bound instances** to ERM, with query-size caveats. Cor. G.8 states an ERM lower bound. | “Source-backed white-box ERM lift” treated as a routine full positive lift. | No | No central realizability upper may be advertised as a general ERM upper by routine composition. ERM is outside the frozen Program target. |
| Open Problem 1 | Asks whether a class of eluder dimension `e(H)` admits a central LU scheme with `poly(e(H),log|X|,log n)` memory; the displayed question does not specify `(epsilon,delta)`. | “Central exact” open problem. | Partial | An exact `(0,0)` upper would answer the existential question strongly, but the source does not state that exactness is the only intended parameterization. Claims must say this explicitly. |

### Unique repaired setting

All later G01 branches, if any, must use:

> Finite binary class `H subseteq {0,1}^X`, worst-case labeled multiset `D` of size at most `n`, arbitrary deletion submultiset `D_I` revealed in full to `Unlearn`, no access to the remaining/original data beyond one central auxiliary string, no per-sample tickets, realizability-testing output, and exact `(0,0)` equality with the retraining output distribution. `Learn` and `Unlearn` may be randomized; memory is the worst-case bit length of the central auxiliary string.

This repair preserves the core central arbitrary-deletion information question while correcting the frontier card. It does **not** permit the project to call the general `(epsilon,delta)` guarantee deterministic exact correctness.

**S1 verdict for R7-G01:** `SOURCE/QUANTIFIER COHERENT AFTER UNIQUE REPAIR`.

## R7-G02 — adaptive unknown-marginal abstention

### Field reconstruction

| Field | Frozen definition | Source support and consequence |
|---|---|---|
| Initial choice | Before play, the adversary fixes one marginal `mu` and one target `f* in F`; neither is revealed to the learner. | Yu–Blanchard Sec. 2 and Edelman–Goel Protocol 1 agree. |
| Round timing | At round `t`, adversary first chooses hidden `c_t`; if injected, it chooses `x_t`; otherwise Nature draws `x_t ~ mu` independently of the past. Learner observes `x_t`, outputs `0/1/perp`, then observes `f*(x_t)`. | No branch may move the adversary after the learner's current action or expose `c_t`. |
| Adaptive filtration | `c_t` and an injected `x_t` may depend on history through `t-1`, including prior observed clean samples and learner actions/labels, but not the learner's unrevealed current private randomness/action. A clean draw remains fresh from `mu`. | This is stronger than an oblivious precommitted sequence but weaker than an adversary reacting to the current prediction. |
| Indicator | The learner never observes whether a round is clean or injected. | Exposing it destroys the problem. |
| Feedback | Freeze the **full-feedback** version: the clean label is revealed after every action, including abstention. | The censored extension exists but is not mixed into this Program. |
| Costs | `MisErr = sum 1{prediction in {0,1} and prediction != f*(x_t)}` on all rounds. `AbsErr = sum 1{prediction=perp and c_t=0}` on clean rounds only. | Abstaining on injected points is free; misclassification is charged on either type. |
| Guarantee convention | Freeze expected combined error `E[MisErr+AbsErr]`, expectation over learner randomness and clean draws, uniformly over legal adaptive adversaries. Pathwise mistake bounds may be used as stronger ingredients but are not silently converted to high probability. | Aligns the common comparison across Yu–Blanchard and Edelman–Goel. |
| Class | One fixed class `F` is supplied to the learner; `VC(F)=d<infinity`. The learner may depend on a declared representation of `F`. | A class sequence is not a fixed-class theorem. |
| Native class access | Information-theoretic access to the declared class/version space is allowed only when stated. Consistency, ERM, reduction/certificate computation, or marginal sampling are not free oracles. | Any efficient claim must separately specify representation and oracle cost; Phase 2R7 does not assume efficiency. |
| Yu–Blanchard reduction dimension | `l`-reduction dimension bounds by `n^{D_l}` the number of restrictions obtained after consistency with at most `l` labeled points on any `n` test points. | Theorem 5 makes finite `O(d log T)`-reduction dimension sufficient against adaptive adversaries; necessity is not given. |
| Edelman–Goel resilient score | An `(m,c,k)` score is bounded, monotone under version-space restriction, and satisfies an extension-robust witness condition. | Theorem 4.3 makes it sufficient for a sublinear rate with explicit dependence; it is not proved necessary. |
| Inference dimension | A known structural sufficient condition converted into a resilient score. | Not a characterization of all finite-VC classes. |
| Certificate dimension | A finite-valued certificate condition with tuple/window/alphabet parameters; Lemma 5.4 converts it to a resilient score and a sublinear upper. | Again sufficient, not necessary in the frozen source. |
| Lower bound | Edelman–Goel construct one VC-1 class with `Omega(sqrt(T))` expected combined error; Yu–Blanchard give oblivious mistake/abstention tradeoffs. | These rule out overly fast rates, not all sublinear learning. |

### Unique setting

All later G02 branches use the full-feedback adaptive protocol and expected combined error exactly as above. The marginal is fixed but unknown; the target is fixed; the clean/injected indicator is hidden; the learner receives no marginal sampler.

**S1 verdict for R7-G02:** `SOURCE/QUANTIFIER COHERENT`.

## S1 terminal check

Neither gap is killed at S1. G01 survives only under the unique repaired `(0,0)` distributional-equality setting; any branch reverting to deterministic correctness as the model, expected memory, hidden deleted tuples, ERM equivalence, or tickets is killed for theorem drift.

