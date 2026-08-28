# Round 2 Interface and Decisive-Obligation Audit

## Fatal-gate summary

| Front | Observable primitive | Native computational interface | Breakthroughs before paper floor | Verdict |
|---|---|---|---:|---|
| F01 | yes in synthetic generator | yes | 2 | reject |
| F02 | routing signals; expert-ablation loss | finite trained MoE forward/ablation | 1 | pass provisionally |
| F03 | declared training maps and a named trace class | finite multistage map; retrain only evaluation oracle | 1 if scoped to an information hierarchy | pass provisionally |
| F04 | black-box transcript | missing counterfactual null sampler | 1, but direct impossibility neighbors | reject |
| F05 | spectra/configurations | optimal configuration requires hidden sweep/hardware oracle | 2 | reject |
| F06 | inputs/outputs/traces | latent “learned algorithm” equivalence missing | 2 | reject |
| F07 | activations/interventions | “same feature” relation missing | 2 | reject |
| F08 | trajectory/risk | proposed parameter statistic is coordinate-dependent | 2 | reject |
| F09 | conditional-marginal queries | explicit finite oracle | 1 | reject by collision, not interface |
| F10 | finite losses, schedule and iterates | exact finite SGD recursion | 1 | pass provisionally |

## R2-G01 — MoE proxy-to-intervention boundary

- **Learner input:** an explicitly encoded finite top-`k` MoE, held-out tokens,
  and its routing outputs.  The mapping question does not grant latent domain labels.
- **Observable primitive:** routing frequency/weight, activation norm, route
  entropy and hidden-state geometry.
- **Explicitly granted oracle:** none to the learner.  Per-token or per-expert
  ablation `delta loss` is the evaluation target.
- **Why native:** deleting/zeroing one expert and rerunning the fixed model is
  the causal operation that pruning/importance claims already invoke.
- **Output:** a regime label or calibrated proxy-to-causal-effect relation, not
  a semantic label for experts.
- **Metric:** held-out rank correlation/calibration/ROC plus confidence intervals.
- **Computational model:** finite forward evaluations on a small trained MoE;
  toy phase map is CPU-feasible.
- **Optimization variables:** none for the basic audit; training variables are
  `E`, `k/E`, balance scope and generator separation.
- **Feasibility from input:** yes.
- **Unknown state/model/occupancy:** none.
- **Contribution type:** structural/causal characterization with empirical falsification.
- **Information model:** observational statistics are available to the proxy;
  interventions are evaluation labels.
- **First finite decisive object:** a prespecified grid with `E in {4,8,16}`,
  at least three `k/E` levels, local versus global/no-aux balancing, and two
  cluster separations, with fixed capacity and matched data.
- **First falsifiable lemma obligation:** reproduce an observational-null regime
  at high redundancy and a sign-stable positive-proxy regime at low redundancy
  across more than one seed/architecture.  Absence of the latter kills the
  positive boundary claim.
- **Second representation theorem:** no, while the target remains ablation
  importance rather than “semantic expertise.”
- **Simultaneous breakthroughs:** one: explain and delimit proxy validity.

### First Decisive Obligation

- **Exact mathematical objects:** a two-layer finite MoE, finite token
  distribution, top-`k` routing, explicit balance penalty and exact ablation loss.
- **Why decisive:** it determines whether redundancy/balance scope can reverse
  the observational-to-interventional relationship rather than merely change a metric.
- **Cheapest falsification:** the high- and low-redundancy cells have the same
  near-zero/sign-unstable proxy effect.
- **Success establishes:** a finite causal phase-boundary object worth a deeper
  equivalence/collision audit.
- **Failure establishes:** the proposed boundary is not present even in the
  favorable native model; a generic new metric is not substituted.
- **Both outcomes valuable:** scientifically yes, but a null-only toy would not
  by itself clear ICLR.
- **CPU/symbolic feasibility:** CPU for small models; exact symbolic analysis
  only for simplified linear experts.
- **Cannot prove:** transfer to production MoEs or semantic expert identity.

## R2-G02 — minimal history for multistage deletion

- **Learner input:** final parameters, deletion identifier/data, the declared
  finite training algorithm, and one declared trace interface: none,
  checkpoints, update sums, Jacobian sketches or Hessian sketches.
- **Observable primitive:** the chosen stored trace; no witness outside that interface.
- **Explicit oracle:** exact delete-and-retrain output is evaluation-only in the
  finite model, never learner input.
- **Why native:** retrain consistency is defined against the declared training
  procedure; storage available at deletion time must have been produced during it.
- **Output:** deletion update or impossibility/equivalence-class certificate.
- **Metric:** distance to delete-then-retrain behavior, trace bits/dimension,
  deletion time and retained-data access.
- **Computational model:** deterministic or seeded finite multistage linear/
  quadratic update maps first; randomized seeds are part of the input model.
- **Optimization variables:** update or decoded history statistic, depending on trace class.
- **Feasibility from input:** yes for each declared trace class.
- **Unknown state/model/occupancy:** none; retaining or retraining on undeclared
  data is forbidden.
- **Contribution type:** information hierarchy/characterization; no universal
  final-model-only algorithm is promised.
- **Information model:** two training histories are indistinguishable if they
  induce the same allowed trace and final state.
- **First finite decisive object:** two 2D, two- or three-stage quadratic
  histories with identical allowed observations but different deletion
  counterfactuals; add one named statistic and test whether it separates them.
- **First falsifiable lemma obligation:** determine whether checkpoints,
  cumulative update matrices, or a strictly smaller sketch is sufficient for
  every history in this finite class.
- **Second representation theorem:** not for a negative hierarchy; yes for a
  broad neural positive algorithm.  The admitted scope excludes the latter from
  the first paper floor.
- **Simultaneous breakthroughs:** one if the result is a strict information
  hierarchy; the record is killed if a positive neural algorithm becomes mandatory.

### First Decisive Obligation

- **Exact objects:** rational quadratic stage losses, rational learning rates,
  deterministic update maps, a deletion index and explicitly defined trace maps.
- **Why decisive:** it reveals whether “history matters” can be sharpened into
  separations between named information interfaces beyond path-oblivious impossibility.
- **Cheapest falsification:** the proposed compressed trace is either equivalent
  to full rollback state or admits an indistinguishable counterexample immediately.
- **Success establishes:** a nontrivial trace hierarchy and a candidate minimal
  sufficient statistic in a finite class.
- **Failure establishes:** final/checkpoint/sketch distinctions collapse or all
  useful statistics are retraining-equivalent; the gap is closed.
- **Both outcomes valuable:** only if failure yields a strict lower bound beyond
  Yu et al.; a restatement is below floor.
- **CPU/symbolic feasibility:** exact rational algebra.
- **Cannot prove:** deletion privacy under adaptive releases or usefulness for
  nonlinear LLMs.

## R2-G03 — exposure weighting versus noncommuting curvature

- **Learner input:** two or more explicitly encoded finite quadratic losses,
  an ordered data schedule, learning-rate sequence, initialization and evaluation loss.
- **Observable primitive:** matrices/vectors of the losses and exact iterates.
- **Explicit oracle:** none.
- **Why native:** these objects define the ordinary one-pass SGD process under study.
- **Output:** a characterization/counterexample separating scalar exposure
  weighting from curvature-order effects.
- **Metric:** exact difference in final/evaluation loss between matched schedules.
- **Computational model:** rational symbolic linear algebra on `2 x 2` matrices.
- **Optimization variables:** none in the first obligation; schedule permutation
  and LR assignment are finite experimental variables.
- **Feasibility from input:** yes.
- **Unknown state/model/occupancy:** none.
- **Contribution type:** structural characterization linked to a verified LLM phenomenon.
- **Information model:** full finite losses and schedule are explicitly known.
- **First finite decisive object:** two-domain 2D quadratics with matched
  cumulative per-domain step exposure; compare commuting versus noncommuting Hessians.
- **First falsifiable lemma obligation:** decide whether the order effect after
  exposure matching vanishes exactly iff the relevant affine update maps
  commute, or produce the smallest counterexample to that equivalence.
- **Second representation theorem:** no.
- **Simultaneous breakthroughs:** one: translate the finite operator boundary
  into an assumption-level explanation without being subsumed by shuffling SGD.

### First Decisive Obligation

- **Exact objects:** rational positive-semidefinite `2 x 2` Hessians `H_1,H_2`,
  centers `a_1,a_2`, two LR levels, two schedules with matched exposure, and
  affine updates `w -> (I-eta H_i)w + eta H_i a_i`.
- **Why decisive:** Luo et al.'s identity-Hessian example cannot express this
  mechanism; the finite object tests whether a genuinely new distinction exists.
- **Cheapest falsification:** a symbolic expansion shows all residual order
  effects are already scalar exposure terms, or the proposed commutator does
  not characterize them.
- **Success establishes:** a sharp boundary between the dominant explanation
  and an additional mechanism.
- **Failure establishes:** a minimal counterexample to the commutator story, or
  closure by existing random-reshuffling theory.
- **Both outcomes valuable:** yes only if the counterexample rules out a widely
  used explanation or gives a sharper invariant; a calculation alone is not a paper.
- **CPU/symbolic feasibility:** exact rational/symbolic.
- **Cannot prove:** large-model causality or the optimal curriculum.

## Fatal interface failures for rejected fronts

- **F01:** no hidden oracle, but a toy discriminator plus cross-architecture,
  natural-context validation are independent breakthroughs.
- **F04:** a sound natural-record membership decision needs the null distribution
  of models trained without the record; ordinary black-box access does not grant it.
- **F05:** “optimal” rank/bit/sparsity allocation is labeled by the exhaustive
  downstream/hardware sweep the method claims to avoid.
- **F06:** internal algorithm identity requires latent-state supervision or an
  equivalence theorem beyond behavioral generalization.
- **F07:** cross-run feature identity is not an observable primitive; defining it
  and preserving causal circuits are separate problems.
- **F08:** raw parameter portraits are changed by function-preserving
  reparameterization; an invariant replacement and a practical guarantee are separate.
- **F09:** interface passes; rejection is a prior-work collision.
