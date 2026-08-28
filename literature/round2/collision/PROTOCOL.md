# Phase 1R2.5 Formulation-Level Collision Audit Protocol

**Status:** `FROZEN BEFORE NEW PHASE 1R2.5 SEARCH OR DIRECTIONAL DERIVATION`

This protocol governs the formulation-level collision audit of the three
mapping-level records `R2-G01`, `R2-G02`, and `R2-G03`.  They are not Ideas,
candidate main theorems, proof programs, selected directions, or commitments
to produce survivors.  The audit is adversarial: its purpose is to close,
demote, or kill formulations that do not survive field-level comparison.

## Scope and success criterion

The audit succeeds when every record has an evidence-backed terminal
disposition.  Zero survivors are permitted.  At most two records may receive
`SURVIVE-TO-IDEA-GENERATION`; no failed record is replaced and no portfolio
balance is enforced.

The only authorized dispositions are:

1. `CLOSED/KILL` — the operational distinction is already supplied, is a
   direct corollary/relabeling, collapses under an exact finite derivation, or
   cannot support the required paper floor under its own interface.
2. `DEMOTE-NOT-THEORY` — the subject may support an empirical or measurement
   study, but no stable quantified theorem-shaped object survives the identity
   gate under the low-compute/native-interface restriction.
3. `PARK-EVIDENCE-INCOMPLETE` — decisive full text or theorem-level evidence
   is unavailable or cannot be verified; absence of evidence is not survival.
4. `SURVIVE-TO-IDEA-GENERATION` — a precise operational object remains after
   formulation-level collision, has a finite decisive obligation, preserves
   the native interface, and meets the gap-specific survival gate below.

No ordinary `HOLD`, ranking, score, champion, Idea Card, candidate main
theorem, full proof, paper experiment, or paper writing is authorized.

## Evidence hierarchy

Decisive claims use the strongest available locus in this order:

1. theorem, proposition, lemma, formal definition, or stated protocol in a
   peer-reviewed primary source;
2. the corresponding locus in a primary preprint;
3. exact symbolic or rational finite-object derivation whose assumptions and
   conclusion are explicitly recorded;
4. full-text method/result statements that do not amount to a theorem;
5. abstract-only or metadata-only evidence.

Levels 4--5 can identify search leads but cannot alone establish theorem-level
closure, equivalence, impossibility, or priority.  Search failure and absence
of an identical phrase are never novelty evidence.  Peer-reviewed, preprint,
workshop/non-archival, and metadata-only records must be labeled separately.

For every closest prior, the audit compares at least: operational definition,
quantifiers, object/input, information access, assumptions, intervention or
update rule, conclusion, finite/asymptotic scope, necessity/sufficiency status,
and residual delta.  Keyword adjacency alone is not collision.

## Common fatal gates

Any record is removed from survivor consideration when one of the following is
established:

- a prior result supplies the same operational object and the same or stronger
  distinction under comparable or weaker assumptions;
- the proposed distinction is a direct algebraic corollary, established
  theorem specialization, or renamed standard object without an ML-specific
  consequence that changes the interpretation or design conclusion;
- the observable primitive, intervention, trace, or optimization input is not
  available under the declared native interface;
- the positive and negative regimes cannot be expressed by stable quantifiers,
  or the finite decisive obligation is ill-defined;
- the contribution requires two independent breakthroughs, hidden large-scale
  empirical validation, or an oracle that the formulation does not grant;
- the strongest surviving result is below the frozen ICLR paper floor.

When the missing evidence is a particular unavailable or unverified full text,
use `PARK-EVIDENCE-INCOMPLETE`, name that source and locus, and do not infer
survival.  Otherwise a fatal gate yields `CLOSED/KILL` or
`DEMOTE-NOT-THEORY` according to whether a theorem identity existed.

## R2-G01 — MoE causal-proxy boundary

### Operational target

The target is a quantified boundary at which a declared observational routing
proxy predicts a native expert-ablation effect, with redundancy and balancing
scope explicitly controlled.  The audit must distinguish causal validity,
association, identifiability, modularity, expert substitutability, and
counterfactual routing quality.

### Theory-identity gate (applied first)

Before deeper collision work, the record must specify all of:

- a finite MoE object and native intervention;
- a proxy and a causal target defined without an unobservable frontier-model
  label;
- quantified positive and negative regimes over declared redundancy and
  balancing variables;
- a theorem-shaped necessity, sufficiency, error bound, or impossibility
  statement with a finite low-compute falsification object;
- an ICLR-level theory message that is not merely a correlation grid or metric
  benchmark.

If these cannot be stated stably from the mapping record and verified prior
objects, disposition is immediately `DEMOTE-NOT-THEORY`; subsequent effort is
limited to documenting collision and status, not inventing a new identity.

### Mandatory comparison families

Inspect the primary full text or strongest verifiable locus for:

- *How Modular Is a Frontier Mixture-of-Experts?* (arXiv:2606.25092);
- *Geometric Routing Enables Causal Expert Control* (arXiv:2604.14434);
- *Awakening Dormant Experts* (arXiv:2604.14246);
- *Mixture-of-Experts with Expert Choice Routing* (arXiv:2202.09368);
- the Engmann, Yoon, Qiu, Guo, and Wang works already routed by Phase 1R2;
- causal intervention, redundancy/substitutability, identifiability, pruning,
  modularity, and conditional-computation theory.

### Terminal conditions

- `CLOSED/KILL`: the same boundary or a stronger causal-identification result
  is already supplied, or the claimed distinction collapses after operational
  definitions are aligned.
- `DEMOTE-NOT-THEORY`: the theory-identity gate fails even if a bounded
  empirical causal audit remains worthwhile.
- `PARK-EVIDENCE-INCOMPLETE`: a specifically named mandatory full text or
  theorem locus is inaccessible and is outcome-decisive.
- `SURVIVE-TO-IDEA-GENERATION`: only if a stable quantified boundary remains,
  is low-compute falsifiable, changes what proxy evidence licenses, and is not
  covered by the mandatory causal/modularity families.

## R2-G02 — minimal history for multistage deletion

### Frozen formal interface

The declared learner is

`w_t = F_t(w_{t-1}; z_t),  t=1,...,T`,

the retrain-consistent counterfactual after deleting `S` is
`w_T^{(-S)}`, and the available trace is
`tau = Tau(z_{1:T}, w_{0:T}, F_{1:T})`.

The audit distinguishes final state, aggregate updates, checkpoints, per-step
gradients, Jacobian/Hessian sketches, full trajectory, and full data/order.  A
trace class `T_1` is strictly more informative than `T_0` for a declared
problem class only if:

1. `T_0` is a deterministic post-processing of `T_1` for every history;
2. no deterministic post-processing of `T_0` recovers `T_1` on all histories;
3. there exist two admissible histories with identical `T_0` trace and
   different `w_T^{(-S)}` for the same declared deletion query; and
4. the proposed sufficient interface has an explicit decoder that returns
   `w_T^{(-S)}` for every admissible history and query, with storage and
   deletion-time accounting.

Randomized traces require the corresponding distributional simulation and
success/error quantifiers; mutual-information intuition alone is insufficient.

### Mandatory comparison families

Search exact/certified unlearning; streaming and communication lower bounds;
checkpointing, pebbling, rollback, and reversible computation; sufficient
statistics and statistical-query models; dynamic data structures and
incremental computation; influence/Newton deletion; online state compression;
and trajectory reconstruction.  Compare the Yu et al. path-oblivious theorem
and all direct citation-chain neighbors at definition/theorem level.

### Terminal conditions

- `CLOSED/KILL`: no strict nontrivial intermediate information class exists
  for the declared class; the hierarchy is rollback/checkpoint replay under a
  new name; the lower bound is Yu et al.'s path-oblivious example or a standard
  communication/pebbling corollary without a new ML consequence; or the
  surviving toy hierarchy is below paper floor.
- `DEMOTE-NOT-THEORY`: the question cannot be stated independently of a
  benchmark-specific storage design or empirical system choice.
- `PARK-EVIDENCE-INCOMPLETE`: an identified theorem/full text is necessary to
  decide whether the intermediate class or lower bound is already known.
- `SURVIVE-TO-IDEA-GENERATION`: only if a nontrivial intermediate trace class,
  a strict necessity/sufficiency boundary, and a concrete ML consequence all
  survive collision, with one finite exact decisive obligation and no second
  representation breakthrough.

## R2-G03 — exposure weighting versus noncommuting curvature

### Frozen formal interface

For component `i_t` and step size `eta_t`, the update is

`x_{t+1} = (I - eta_t H_{i_t}) x_t + eta_t b_{i_t}`.

Every comparison must state exactly: the scalar-exposure invariant being
matched (global, per-component, or quality-bin); component order; the
time-indexed learning-rate schedule; initialization; terminal evaluation risk;
whether curvature commutation means pairwise matrix commutation or commutation
of the full affine maps; and what data-quality quantity is observable before
training.  No silent switch among these meanings is allowed.

### Required finite derivation

Derive exact affine products for two and three quadratic components.  Separate
first-order scalar-exposure terms, pairwise matrix commutators, nested/product
terms, affine-bias terms, and finite-horizon versus asymptotic statements.  A
grid or floating-point trace is not exact; rational/symbolic identities must
state the finite algebra that makes them exact.

### Mandatory comparison families

Inspect random reshuffling, cyclic/incremental gradient, ordered matrix
products, noncommutative arithmetic--geometric mean inequalities, operator
splitting, Baker--Campbell--Hausdorff expansions, switched systems,
curriculum/data-order theory, learning-rate interaction, Lie products, and
nested commutators.  Read Liu COLT 2026 in full and traverse the decisive
citation chain; compare Luo, Lok, Liu, and relevant reshuffling lower bounds at
theorem level.

### Terminal conditions

- `CLOSED/KILL`: the boundary is exactly affine-map commutation or a standard
  ordered-product/BCH consequence; matrix commutators alone fail because of
  known affine bias terms; the remaining statement is subsumed by
  reshuffling/cyclic-gradient theory; or the ML-specific interpretation does
  not change after matched exposure.
- `DEMOTE-NOT-THEORY`: only empirical large-model quality labels can define the
  claimed regimes and no stable finite mathematical object remains.
- `PARK-EVIDENCE-INCOMPLETE`: a specifically identified full-text theorem is
  needed to decide collision.
- `SURVIVE-TO-IDEA-GENERATION`: only if the exact finite derivation reveals a
  nonstandard invariant beyond relabeled noncommutativity, the prior-work audit
  leaves it open, and it yields a distinct ML design/interpretation consequence
  under observable data and no hidden oracle.

## Search and citation-graph protocol

Search proceeds from mandatory named sources to backward/forward theorem
chains and then to cross-community formulations.  Each query or traversal is
recorded with date, community, source type, read locus, and effect.  The
citation graph distinguishes direct citation, shared mathematical object,
method analogy, and only-keyword adjacency.  New verified sources are added to
the global bibliography without altering existing keys unnecessarily.

Bibliographic verification records title, author list, year, venue/status, and
persistent identifier using at least two independent metadata endpoints for a
decisive source where feasible; theorem content is taken from the primary full
text, not metadata aggregators.

## Red-team and survivor rule

An independent Reviewer-2 pass attacks, for each gap: hidden redefinition,
theorem identity, native-interface access, exactness, prior-work equivalence,
single-breakthrough status, and ICLR paper floor.  A record reaches the
disposition board only after this pass.

`SURVIVE-TO-IDEA-GENERATION` requires all common and gap-specific gates.  High
importance, popularity, or incomplete searching cannot compensate for a fatal
gate.  If more than two records would otherwise survive, the protocol is not
relaxed; the least collision-resolved record is `PARK-EVIDENCE-INCOMPLETE`
pending a specified audit.  The survival cap is not a target.

## Freeze and amendment rule

The SHA-256 and freeze time of this file are recorded in `DECISION_LOG.md`
before any Phase 1R2.5 new literature query, full-text traversal, directional
derivation, or finite algebra probe.  This file is not overwritten after
freeze.  Any necessary correction is appended as an amendment with time,
reason, old/new hash, and whether results had been observed.  An amendment may
clarify an undefined clerical point but may not weaken a fatal gate in response
to adverse evidence.
