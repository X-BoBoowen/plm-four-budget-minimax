# Phase 1R8 Historical Exclusion Manifest

**Status:** `FROZEN BEFORE DOMAIN SELECTION AND BEFORE ANY ROUND-8 QUERY`  
**Manifest version:** `R8-HX-v1`  
**Freeze time:** `2026-08-09T21:33:52.6511742+08:00`  
**Observation state:** no Round-8 query, source result, domain result, Object
Card, uncertainty or eligibility record had been observed.  This manifest
normalizes existing scientific state only; it revives nothing.

## 1. Historical authority collection

The collection contains **156 unique files**: every file under `ideas/`,
`programs/round6/`, `programs/round7/`, `strategy/phase1r4/`,
`strategy/phase1r5/`, the pre-Round-8 `literature/` tree, and `review/`, plus
`strategy/FAILURE_FUNNEL.md`, `LESSONS_FROM_G07.md`, `DECISION_LOG.md`, and
`PROJECT_STATE.md`.

The canonical collection hash is SHA-256 of UTF-8 newline-joined,
repository-relative, path-sorted rows `relative/path=file_SHA256`:

`8B5F20A221FCF9AB5B211183CCD7F5E8FA196F216D708857B14FEA3D7C5610EC`.

Root-level counts and snapshot hashes are in the frozen
`strategy/phase1r8/EXECUTION_PROTOCOL.md`.  Canonical source loci below refer
to the section/ID in the named ledger; individual primary-work loci remain in
the corresponding historical literature ledger.

## 2. Eight comparison axes

Every new Object must differ materially from its closest family on all eight:

1. **ML problem**;
2. **learner input**;
3. **unavailable information**;
4. **target**;
5. **mathematical object**;
6. **exact uncertainty**;
7. **native falsifier**; and
8. **closest theorem community**.

`SAME`, cosmetic renaming, parameter changes, or inherited fatal mechanisms
close as `CLOSE — HISTORICAL REOPENING`.  `UNRESOLVED` on an identity-critical
axis prevents validity.  A new application name, source, date or domain label
does not establish independence.

## 3. Canonical family register — Round 1 and G07

| Family / aliases | Frozen disposition | ML problem | Native input; unavailable information | Target; mathematical object | Exact uncertainty; native falsifier | Closest theorem community; first fatal gate | Source locus |
|---|---|---|---|---|---|---|---|
| `HX-001`: G01 | `DEMOTE` | ICL algorithm switching under prior shift | prompts/meta-training; latent task prior unavailable | learned selector risk; mixture/Bayes selector | whether training learns a shift-robust switch; compare same capability with different learned selector | in-context/meta-learning; collision/significance | `FAILURE_FUNNEL.md` A:G01 |
| `HX-002`: G02 | `CLOSED/KILL` | monotonic test-time compute | sampled answers/verifier scores; ground truth unavailable | minimax selection error; correlated candidate set | whether more compute always helps; nonmonotone Best-of-Majority instance | test-time selection; direct collision | `FAILURE_FUNNEL.md` A:G02 |
| `HX-003`: G03 | `CLOSED/KILL` | imperfect-view multimodal identification | paired/misaligned views; latent factors unavailable | latent recovery; multiview observation model | joint missing/misaligned/near-identifiable boundary; normalized theorem-cell comparison | multiview identifiability; problem identity/collision | `FAILURE_FUNNEL.md` A:G03 |
| `HX-004`: G04 | `CLOSED/KILL` | finite-width feature-learning crossover | trained finite network/sample/steps; population feature map unavailable | test risk; joint width–sample–time limit | whether clean crossover cell is open; direct joint-scaling theorem | neural scaling/feature learning; direct collision | `FAILURE_FUNNEL.md` A:G04 |
| `HX-005`: G05 | `CLOSED/KILL` | diffusion versus flow on singular data | learned score/velocity under differing norms; common exact interpolant unavailable | sampling error; stochastic/deterministic interpolants | meaningful rate separation after common normalization; same-class norm reduction | generative flows/diffusions; standard mathematics/collision | `FAILURE_FUNNEL.md` A:G05 |
| `HX-006`: G06 | `CLOSED/KILL` | adaptive conformal validity–informativeness | calibration/declared shift access; future labels unavailable | coverage and set loss; loss-vector robust prediction | native minimax frontier; full-text loss-vector reduction | conformal/online prediction; direct collision | `FAILURE_FUNNEL.md` A:G06 |
| `HX-007`: G07, G07-I01 | `PARK / NO CREDIT` | offline optimal-comparator learning under low IBE | fixed offline tuples/features; model, planner, occupancy and cross-world access unavailable | robust policy regret; compatible-model rectangle | transition-ambiguous one-sided rectangle plus tuple-only selector; cross-model transition/occupancy attack | offline/robust RL, Ordec; proof-route and computational realization | `FAILURE_FUNNEL.md` A:G07/B:I01; `ideas/KILLED_IDEAS.md` I01 |
| `HX-008`: G07-I02 | `DEMOTE/PARK` | exact-setting square-root hard family | frozen offline tuples/features; hidden model access unavailable | minimax value separation; mean-cancelled compatible worlds | fixed-scale square-root construction; residual certificates for optimality/coverage/IBE/observation/value | offline-RL lower bounds; no surviving finite mechanism | `FAILURE_FUNNEL.md` B:I02 |
| `HX-009`: G07-I03 | `KILL` | margin-dependent exponent from feature-mean coverage | offline tuples/mean coverage; pointwise local error unavailable | regret exponent; action-margin event | mean-coverage localization; finite class separating mean from action disagreement | offline-RL margin theory; nonobservable condition | `FAILURE_FUNNEL.md` B:I03 |
| `HX-010`: G07-I04 | `KILL` | occupancy transversality characterization | data features; true occupancy body/covariance scale unavailable | learnability boundary; occupancy angle | tie-quotiented scale-aware geometry; harmless flat face and vanishing-covariance stress tests | offline-RL geometry; observability/tautology | `FAILURE_FUNNEL.md` B:I04 |
| `HX-011`: G07-I05 | `FAILED AT GENERATION` | compatible-model policy disagreement modulus | confidence-set models; true decision loss unavailable | robust regret; weighted disagreement | noncircular coefficient; weighted/unweighted harmless-tie comparison | robust decision/Ordec; collision/circularity | `FAILURE_FUNNEL.md` B:I05 |
| `HX-012`: G07-I06 | `KILL; ID RETIRED` | approximate-comparator exponent interpolation | offline tuples and global comparator gap; local advantages unavailable | regret exponent; proposed geometric mean | product mechanism as gap tends to zero; rare-state/scaling/mixture forks | offline-RL interpolation; proof-route/standardness | `FAILURE_FUNNEL.md` B:I06 |
| `HX-013`: G07-I07 | `FAILED AT GENERATION` | statistical–computational separation in frozen offline RL | offline tuples only; interactive/generative oracles unavailable | sample/runtime separation; reduction | baseline-preserving hardness; exact field-preserving reduction/oracle barrier | computational RL; no credible reduction/hidden oracle | `FAILURE_FUNNEL.md` B:I07 |
| `HX-014`: G08, R6-RS04 | `CLOSED/KILL` | recursive synthetic filtering and tail collapse | generated samples/verifier/clean refresh; true tail unavailable | diversity/quality dynamics; selection recursion | selection preserves versus collapses tails; published power-law collapse family | model collapse/synthetic data; direct collision | `FAILURE_FUNNEL.md` A:G08; `round6/GENERATION_KILLS.md` RS04 |
| `HX-015`: G09 | `CLOSED/KILL` | preference recovery under stacked misspecification | preferences/policy/support; true reward unavailable | preference target; triple-pathology model | coherent common-cell recovery boundary; component theorem map | preference learning; manufactured problem identity/collision | `FAILURE_FUNNEL.md` A:G09 |

## 4. Canonical family register — Round 2

| Family / aliases | Frozen disposition | ML problem | Native input; unavailable information | Target; mathematical object | Exact uncertainty; native falsifier | Closest theorem community; first fatal gate | Source locus |
|---|---|---|---|---|---|---|---|
| `HX-016`: P-R2-01 | `REJECTED` | unified long-context degradation | token histories/architecture traces; latent mechanism unavailable | degradation risk; heterogeneous mechanism families | one common boundary; matched mechanism-discrimination family | long-context theory; double bridge/sub-floor | `FAILURE_FUNNEL.md` C:P-R2-01 |
| `HX-017`: P-R2-02, R2-G01 | `DEMOTE-NOT-THEORY` | router proxy predicts causal expert importance | router statistics/ablations; coalition substitutability unavailable | expert-importance decision; routing proxy | noncircular observable sufficiency; same proxy/separated ablation response | MoE interpretability; nonobservable/compute dependence | `FAILURE_FUNNEL.md` C:P-R2-02/R2-G01 |
| `HX-018`: P-R2-03, R2-G02 | `CLOSED/KILL` | minimal stored history for exact unlearning | initial data/state/deletion requests; deleted data unavailable | minimum retained bits; counterfactual-answer quotient | strict final<trace<log hierarchy; quotient/decoder-cost test | exact unlearning/compression; tautological formulation/collision | `FAILURE_FUNNEL.md` C:P-R2-03/R2-G02 |
| `HX-019`: P-R2-04 | `REJECTED` | black-box natural-record membership | black-box model queries; native train/nontrain counterfactual unavailable | membership truth; same-output worlds | identifiability from ordinary queries; same-transcript train/nontrain pair | privacy/membership inference; hidden oracle | `FAILURE_FUNNEL.md` C:P-R2-04 |
| `HX-020`: P-R2-05 | `REJECTED` | PEFT rank/bit/sparsity allocation | spectra/configurations; downstream labels/hardware sweep unavailable | utility/latency optimum; joint allocation | oracle-free choice; same spectra/opposite utility pair | PEFT/compression; hidden target/compute | `FAILURE_FUNNEL.md` C:P-R2-05 |
| `HX-021`: P-R2-06 | `REJECTED` | identify reasoning mechanism from behavior | input/output behavior; internal algorithm identity unavailable | mechanism recovery; behavioral equivalence class | unique mechanism identifiability; same behavior/different implementation | mechanistic interpretability; nonobservable condition | `FAILURE_FUNNEL.md` C:P-R2-06 |
| `HX-022`: P-R2-07 | `REJECTED` | cross-run SAE feature identity plus causal circuits | dictionaries/activations/interventions; semantic identity unavailable | feature/circuit equivalence; paired dictionaries | one criterion preserves both identity and effect; matched proxy/different intervention | sparse autoencoders/causal tracing; double bridge/collision | `FAILURE_FUNNEL.md` C:P-R2-07 |
| `HX-023`: P-R2-08 | `REJECTED` | parameter-trajectory TTA boundary | parameters/unlabeled stream; invariant function metric unavailable | adaptation/stopping risk; coordinate path | parameter portrait predicts success; function-preserving reparameterization | test-time adaptation; sub-floor/double bridge | `FAILURE_FUNNEL.md` C:P-R2-08 |
| `HX-024`: P-R2-09 | `REJECTED` | dependency boundary for parallel decoding | masked-token conditionals; hidden joint dependency unavailable | decoding/query complexity; dependency graph | finite dependency cell; theorem-cell comparison | parallel decoding; direct collision | `FAILURE_FUNNEL.md` C:P-R2-09 |
| `HX-025`: P-R2-10, R2-G03, R6-RS03 | `CLOSED/KILL` | curriculum/order/curvature or forgetting via ordered updates | samples/ordered affine updates; nonlinear population predictor unavailable | final trajectory/forgetting; ordered product/commutator | scalar exposure invariant; rational adjacent-order expansion | optimization dynamics/BCH; standard mathematics/reopening | `FAILURE_FUNNEL.md` C:P-R2-10/R2-G03; `round6/GENERATION_KILLS.md` RS03 |

## 5. Canonical family register — Round 3

| Family / aliases | Frozen disposition | ML problem | Native input; unavailable information | Target; mathematical object | Exact uncertainty; native falsifier | Closest theorem community; first fatal gate | Source locus |
|---|---|---|---|---|---|---|---|
| `HX-026`: F01, R3-S01 | `CLOSED` | learned retrieval stopping from scores | retriever scores/datastore; relevance/noise law unavailable | optimal retrieval count; score transcript | score-only sufficiency; score-identical/opposite-count worlds | RAG/retrieval; quantifier/nonobservable mismatch | `FAILURE_FUNNEL.md` D:F01/S01 |
| `HX-027`: F02 | `CLOSED` | weight-only model-merge predictor | checkpoints/weight geometry; risk, Hessian/Fisher unavailable | merge risk; parameter geometry | weight-only identifiability; symmetric weights/opposite risk | model merging; nonobservable/hidden oracle | `FAILURE_FUNNEL.md` D:F02 |
| `HX-028`: F03, R3-S02 | `CLOSED` | gold-free weak-to-strong boundary | weak labels/unlabeled features; gold labels unavailable | strong-model improvement; expansion condition | cross-regime criterion; matched weak tables/flipped gold component | weak-to-strong learning; quantifier/nonobservable mismatch | `FAILURE_FUNNEL.md` D:F03/S02 |
| `HX-029`: F04, R3-S04, R6-RS09 | `CLOSED` | sample-only partially performative regret/intervention rank | on-policy samples; response decomposition/stable path unavailable | performative comparator regret; latent response map | native identifiability/rank; same-law/opposite-comparator decompositions | performative prediction; nonobservable/reopening | `FAILURE_FUNNEL.md` D:F04/S04; RS09 |
| `HX-030`: F05 | `CLOSED` | Byzantine heterogeneity frontier | distributed gradients/messages; honest-client identity unavailable | robust rate/breakdown; heterogeneity class | new joint frontier; theorem grid | Byzantine learning; direct collision | `FAILURE_FUNNEL.md` D:F05 |
| `HX-031`: F06 | `CLOSED` | strategic human abstention | human/model decisions; verified behavioral premise unavailable | abstention utility; strategic adversary | native human phenomenon; source-validation/collision check | human-AI/selective prediction; problem identity | `FAILURE_FUNNEL.md` D:F06 |
| `HX-032`: F07, R3-S03 | `CLOSED` | public robust unforgeable watermark | public detector/edits; semantic-quality oracle unavailable | detection/security; edit game | one common threat interface; same-interface finite scheme audit | watermarking/coding; quantifier/nonobservable mismatch | `FAILURE_FUNNEL.md` D:F07/S03 |
| `HX-033`: F08 | `CLOSED` | adaptive-reuse contamination test | scores/holdout history; prior exposure unavailable | reuse versus exposure diagnosis; adaptive evaluation trace | unified estimator; same score/different histories | adaptive data analysis/contamination; access mismatch | `FAILURE_FUNNEL.md` D:F08 |
| `HX-034`: F09 | `CLOSED` | end-to-end tool-agent certification | supplied formal spec/logs; hidden-world grounding unavailable | world-task correctness; formal certificate | spec adequacy implies task truth; same spec/different world truth | agents/formal verification; quantifier/nonobservable mismatch | `FAILURE_FUNNEL.md` D:F09 |
| `HX-035`: F10, R3-S05 | `CLOSED` | memory decay predicts self-play last iterate | learning-rule code/game feedback; semantic memory property unavailable | last-iterate convergence; transfer function | universal memory criterion; paired finite/linear-memory rules | game learning/dynamics; nonobservable/collision | `FAILURE_FUNNEL.md` D:F10/S05 |
| `HX-036`: F11 | `CLOSED` | sequence expressivity predicts learnability | architecture/data; optimization success unavailable | trainability/length generalization; expressivity class | capacity-to-learning implication; same expressivity/different learning | sequence models; quantifier/collision | `FAILURE_FUNNEL.md` D:F11 |
| `HX-037`: F12 | `CLOSED` | invariant learning recovers latent grouping | observed environments; latent groups/sufficiency unavailable | latent recovery; invariant predictor | observable recovery guarantee; same observables/different grouping | invariant learning; nonobservable/hidden oracle | `FAILURE_FUNNEL.md` D:F12 |

## 6. Canonical family register — Rounds 4 and 5

| Family / aliases | Frozen disposition | ML problem | Native input; unavailable information | Target; mathematical object | Exact uncertainty; native falsifier | Closest theorem community; first fatal gate | Source locus |
|---|---|---|---|---|---|---|---|
| `HX-038`: R4-O01 | `KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT` | second-moment precision in AdamW | rational objective/trajectory/state quantizer; adaptive precision oracle unavailable | stationarity; rounded `(w,m,v)` recursion | log-horizon mantissa necessity; rescaling/conjugacy or global stability falsifier | quantized optimization; cap exhausted/no exact finite reduction | `phase1r4/OBJECT_POOL.md` O01; kernel `RESULT.md` |
| `HX-039`: R4-O02 | `CLOSE — DIRECT COLLISION` | batch/order changes Adam margin geometry | labeled finite data/order; population labels unavailable | limiting classifier margin; incremental Adam | order-dependent geometry; published l2/linf construction | implicit bias; direct collision | `phase1r4/OBJECT_POOL.md` O02 |
| `HX-040`: R4-O03 | `CLOSE — DIRECT COLLISION` | curvature necessity for oversquashing | graph/GCN; task labels unavailable | Jacobian attenuation; discrete curvature | negative curvature necessary?; published positive-curvature severe family | GNN oversquashing; direct collision | `phase1r4/OBJECT_POOL.md` O03 |
| `HX-041`: R4-O04 | `CLOSE — DIRECT COLLISION` | effective resistance controls GNN sensitivity | graph/MPNN; optimal rewiring unavailable | Jacobian sensitivity; Laplacian resistance | resistance upper control; theorem specialization | graph learning/spectral graph; direct collision | `phase1r4/OBJECT_POOL.md` O04 |
| `HX-042`: R4-O05 | `CLOSE — DIRECT COLLISION` | cross-resolution operator equivalence | sampled functions/frames; continuum oracle unavailable | same continuous operator; commuting representation | alias-free iff; published squaring/commuting example | neural operators/sampling; direct collision | `phase1r4/OBJECT_POOL.md` O05 |
| `HX-043`: R4-O06 | `CLOSE — DIRECT COLLISION` | separate sample/grid/truncation error | gridded function pairs; true continuum coefficients unavailable | excess risk; Fourier operator estimator | three-term separation; published upper/lower | operator learning; direct collision | `phase1r4/OBJECT_POOL.md` O06 |
| `HX-044`: R5-O01 | `CLOSE — STANDARD MATHEMATICS` | exact deletion versus influence ordering | full ridge data; population contribution unavailable | leave-one-out order; PRESS scalars | order equality; finite pairwise sign comparison | data attribution/PRESS; standard calculation | `phase1r5/OBJECT_POOL.md` O01 |
| `HX-045`: R5-O02 | `CLOSE — HISTORICAL REOPENING` | finite-trajectory attribution order | affine updates/order; semantic contribution unavailable | attribution invariance; affine products | swap invariance; nonzero adjacent commutator | trajectory attribution; reopening HX-025 | `phase1r5/OBJECT_POOL.md` O02 |
| `HX-046`: R5-O03 | `CLOSE — STANDARD MATHEMATICS` | top-p support from interval probabilities | known automaton/probability intervals; true point unavailable | forced support; rational order polytopes | unique support?; two feasible vectors | robust decoding/LP; standard sorting/LP | `phase1r5/OBJECT_POOL.md` O03 |
| `HX-047`: R5-O04 | `CLOSE — DIRECT COLLISION` | DFA learning from NSP labels | positive strings/NSP labels; membership/equivalence queries unavailable | weak/PAC language learning; padded ADFA | whether NSP removes hardness; published reduction | automata learning; direct collision | `phase1r5/OBJECT_POOL.md` O04 |
| `HX-048`: R5-O05 | `CLOSE — STANDARD MATHEMATICS` | truncated hypergradient descent sign | finite quadratic matrices; general lower optimum unavailable | descent direction; matrix polynomial inner product | sign trichotomy; exact scalar evaluation | bilevel optimization; standard calculation | `phase1r5/OBJECT_POOL.md` O05 |
| `HX-049`: R5-O06 | `CLOSE — DIRECT COLLISION` | LLUC differentiability at degenerate optimum | explicit polynomial/solution; latent solution branches unavailable | differentiability; vanishing-order map | iff vanishing condition; published lemma/path | bilevel/variational analysis; direct collision | `phase1r5/OBJECT_POOL.md` O06 |

## 7. Canonical family register — Round 6

| Family / aliases | Frozen disposition | ML problem | Native input; unavailable information | Target; mathematical object | Exact uncertainty; native falsifier | Closest theorem community; first fatal gate | Source locus |
|---|---|---|---|---|---|---|---|
| `HX-050`: R6-RS01, R6-P01 | `KILL — KERNEL NOT REPRESENTATIVE` | optimizer-dependent scaling exponent | `(F,y)`, Gram preconditioner, held-out risk; population spectral/source tail unavailable | asymptotic exponent; preconditioned spectral measure | exponent versus prefactor boundary; K2 low-edge representativeness attack | scaling/random matrices; nonrepresentative kernel | `round6/PROGRAM_POOL.md` P01; tournament `FINAL_DECISION.md` |
| `HX-051`: R6-RS02 | `FAILED AT GENERATION` | optimizer-dependent neural collapse | supervised features/update/decay; full adaptive dynamics unavailable | collapse regime; class-Gram dynamics | new optimizer boundary; current NC0/decay theorem | neural collapse; current-work collision | `round6/GENERATION_KILLS.md` RS02 |
| `HX-052`: R6-RS05 | `FAILED AT GENERATION` | label-budget TTA adaptation/stopping | stream/sparse labels; clean risk unavailable | safe adaptation/stopping; feedback process | joint label complexity; adaptation/monitoring separation | TTA/sequential monitoring; double bridge/collision | `round6/GENERATION_KILLS.md` RS05 |
| `HX-053`: R6-RS06 | `FAILED AT GENERATION` | unlabeled function-calibrated merging | checkpoints/unlabeled inputs; downstream labels unavailable | merge risk; teacher KL | unlabeled sufficiency; same calibration/opposite target risk | model merging; identifiability/collision | `round6/GENERATION_KILLS.md` RS06 |
| `HX-054`: R6-RS07 | `FAILED AT GENERATION` | LoRA lazy-to-feature boundary | base/factors/gradients; nonlinear representation law unavailable | dynamics regime; rank/scale system | transition phase; rank-one nonrepresentativeness attack | PEFT dynamics; crowded/nondecisive | `round6/GENERATION_KILLS.md` RS07 |
| `HX-055`: R6-RS08 | `FAILED AT GENERATION` | SAE intervention equivalence | activations/dictionary/intervention; downstream nonlinear control unavailable | causal control; reachable cone | geometric equivalence; cone calculation versus nonlinear lift | interpretability/SAE; standard kernel/double bridge | `round6/GENERATION_KILLS.md` RS08 |
| `HX-056`: R6-RS10 | `FAILED AT GENERATION` | conformal validity–informativeness under shift | calibration plus declared shift access; future labels unavailable | coverage/set size; robust test polytope | common-access boundary; robust-testing/LP reduction | conformal prediction; standard/crowded | `round6/GENERATION_KILLS.md` RS10 |

`R6-RS03`, `R6-RS04`, and `R6-RS09` are canonical aliases of `HX-025`,
`HX-014`, and `HX-029` respectively; they are not omitted.

## 8. Canonical family register — Round 7

| Family / aliases | Frozen disposition | ML problem | Native input; unavailable information | Target; mathematical object | Exact uncertainty; native falsifier | Closest theorem community; first fatal gate | Source locus |
|---|---|---|---|---|---|---|---|
| `HX-057`: R7-T01 | `FALSE TENSION / ACCESS MISMATCH` | diffusion guidance versus data modification | guidance/model versus source distribution; common access unavailable | sampling control; vector field/distribution | alleged contradiction; access-field comparison | generative modeling; access mismatch | `round7/frontier/MAPPING_KILLS.md` T01 |
| `HX-058`: R7-T02 | `FALSE TENSION / ACCESS MISMATCH` | transformer expressivity components | attention-only versus MLP/multihead; common architecture unavailable | expressivity; architecture classes | common limitation; architecture/quantifier comparison | transformer theory; access/object mismatch | `MAPPING_KILLS.md` T02 |
| `HX-059`: R7-T03 | `HISTORICAL REOPENING` | optimizer-dependent scaling | optimizer/scaling data; population mechanism unavailable | scaling law; optimizer filter | same as HX-050/051; historical mechanism comparison | scaling/optimization; reopening | `MAPPING_KILLS.md` T03 |
| `HX-060`: R7-T04 | `DIRECT COLLISION` | high-probability verifier obstruction | samples/verifier; truth unavailable | selection reliability; verifier statistics | obstruction boundary; ICLR-2026 theorem | test-time verification; direct collision | `MAPPING_KILLS.md` T04 |
| `HX-061`: R7-T05 | `HISTORICAL REOPENING` | universal minimal history | retained state/deletions; deleted data unavailable | exact unlearning state; quotient | same as HX-018; quotient audit | unlearning/compression; reopening | `MAPPING_KILLS.md` T05 |
| `HX-062`: R7-T06 | `OBJECT INVALID / NONOBSERVABLE` | selector under unavailable population score | finite samples; population likelihood/risk unavailable | selection risk; latent criterion | native selector?; same samples/opposite population quantities | decision theory; hidden/nonobservable | `MAPPING_KILLS.md` T06 |
| `HX-063`: R7-T07 | `DIRECT COLLISION` | stable expressive graph positional encoding | graph/encoding; latent task unavailable | stability/expressivity; positional map | simultaneous guarantee; ICLR-2024 theorem | graph representation; direct collision | `MAPPING_KILLS.md` T07 |
| `HX-064`: R7-T08 | `NONREPRESENTATIVE MICROCOSM` | global DP class-existence question | privacy learner/class; global class structure unavailable to local family | private learnability; concept class | finite family decides global existence?; representativeness attack | differential privacy learning; nonrepresentative | `MAPPING_KILLS.md` T08 |
| `HX-065`: R7-T09, R7-G01, G01-U/L/C | `NO PROGRAM; POSSIBLE PREMATURE CLOSE — NO REVIVAL` | exact centralized unlearning memory | finite class/data/deletion IDs/central state; deleted examples/tickets unavailable | worst-case retained bits; version-space incidence | central compression versus trace lower; universal theorem/circular response table attacks | unlearning/compression/data structures; full-open-problem/circular/double bridge | `round7/frontier/SYNTHESIS_INPUT_SET.md` G01; `synthesis/GENERATION_KILLS.md` |
| `HX-066`: R7-T10, R7-G02, G02-U/L/C | `NO PROGRAM; POSSIBLE PREMATURE CLOSE — NO REVIVAL` | prediction with abstention under adaptive clean-label injections | labeled stream/history; clean marginal/round indicator/target unavailable | combined error; adaptive restriction tree | finite-VC adaptive learnability boundary; certificate completeness/hard-tree attack | online learning/selective prediction; nonrepresentative/double breakthrough | `SYNTHESIS_INPUT_SET.md` G02; `synthesis/PROGRAM_POOL.md` |
| `HX-067`: R7-T11 | `DOUBLE/MULTIPLE BREAKTHROUGH` | information allocation plus representation learning | observations/actions; learned representation unavailable | decision performance; allocation rule | allocation alone suffices?; same allocation/different representation | active/representation learning; multiple bridges | `MAPPING_KILLS.md` T11 |
| `HX-068`: R7-T12 | `FALSE TENSION / ACCESS MISMATCH` | reasoning compute versus environment interaction | internal tokens versus external feedback; common information unavailable | task reward; two information channels | comparable compute law?; access-order comparison | reasoning/agents; access mismatch | `MAPPING_KILLS.md` T12 |
| `HX-069`: R7-T13 | `FALSE TENSION / ACCESS MISMATCH` | game hardness versus structured efficiency | general encoded game versus structured mechanism; common class unavailable | equilibrium/runtime; game encodings | sharp boundary in one class?; encoding comparison | algorithmic game theory; access/class mismatch | `MAPPING_KILLS.md` T13 |
| `HX-070`: R7-T14 | `BELOW PAPER-THEOREM FLOOR` | private experts logarithmic factor | expert losses/private feedback; hidden losses unavailable | regret; private experts | isolated log improvement; existing-rate comparison | online learning/privacy; intrinsically sub-floor | `MAPPING_KILLS.md` T14 |

## 9. Alias completeness and preserved states

- All 46 stage-specific rows in `strategy/FAILURE_FUNNEL.md` map to
  `HX-001`–`HX-037`.
- All six R4 Objects map to `HX-038`–`HX-043`; `R4-O01` remains
  `KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT`.
- All six R5 Objects map to `HX-044`–`HX-049` and remain closed.
- All ten Round-6 raw sketches map to `HX-014`, `HX-025`, `HX-029`, and
  `HX-050`–`HX-056`; `R6-P01` remains killed and cannot be repaired.
- All fourteen Round-7 tension IDs map to `HX-057`–`HX-070`; the two synthesis
  survivors map to `HX-065`–`HX-066`, have no Program, and retain the
  process-only label `POSSIBLE PREMATURE CLOSE — NO REVIVAL` with zero credit.
- `G01/G02` are not active IDs; `NO PROGRAM CLEARS PHASE 2R7` remains
  authoritative.

No canonical family is upgraded by grouping.  Aliases remain traceable in both
directions through the family/aliases column and source loci.

## 10. Cross-cutting immediate exclusions

The following mechanisms close a new record even without an exact alias:

1. learner-observable claims built from population/teacher/answer quantities;
2. false tension across different access or interaction models;
3. constant-size toy substituted for a dimension-growing tail/global class;
4. short trajectory substituted for long-horizon dynamics;
5. training identity substituted for population risk;
6. parameterization that writes the claimed exponent/phase into the input;
7. finite sort, LP, sign, Taylor expansion or ordered product as research;
8. a local result still needing an independent representation,
   identifiability, algorithmic or systems theorem;
9. hardness imported from another encoding/oracle model;
10. search non-hit used as novelty or feasibility evidence;
11. theorem anchors with incompatible target, feedback, comparator or limits;
12. generic arbitrary-label/off-support no-free-lunch falsifiers.

## 11. Canonical row hashes

Each row hash is SHA-256 of the UTF-8 bytes of its complete Markdown data row
in Sections 3–8.  This makes row identity independently auditable inside
manifest version `R8-HX-v1`.

| Family | Row SHA-256 |
|---|---|
| `HX-001` | `F28B6528B8711DE42D8E92860FB6AF8102161A95018794F54CC72C5A2BA30E15` |
| `HX-002` | `8EB74B824CDC5F535EA5FBEEA4944DDC793326A62924B417A5DEDEFFA54D6FA7` |
| `HX-003` | `F6559083665F640D667BE19930372BFBC2EAB7712836BA7ABB107D64980F607A` |
| `HX-004` | `755D0E9CF736148C388F9B0BCBDCA32D056379B227F36D31AAF3D0DDCFB0B5DD` |
| `HX-005` | `936173EB0E28A750D2360EFD69D4BC2405FC0960138F1038F86FE83EFCCC8472` |
| `HX-006` | `02457C2BFEB62ABD1B4337BB32FDBF445882F2030DE7115BB1C228CDCFB63A85` |
| `HX-007` | `28913D729FB9D077F64BF3C99E5C1360F87A6F42422A1D8CD1734C64AF4F9F5E` |
| `HX-008` | `B07F108A103F15A9E88E41EF9D028AD517C7D9848CA047E103C0C81B9F471554` |
| `HX-009` | `A1A29A0DDCB9A44393B26F5258A960660DF5A060301E9F4DD1C96E912DCE4FE6` |
| `HX-010` | `33392B7B39266F597147C3E0DECBB5608456DAF2EF8F23E8E94F91DF68C969FC` |
| `HX-011` | `57A5897DC259287819747422F466F997D0FFA0FF8A6075FABE3B1A2FDF8BB6CF` |
| `HX-012` | `3DA2A0116DDCE1B0ABBCD3057886D5ED59FF6E43B05924C8EEFD657A5DD388C7` |
| `HX-013` | `234035BFB0AA340FF133F6482E52348F567009DDBDAA7D74245305267F0CA67D` |
| `HX-014` | `1B9E9D0B75671A889F3BDF9B5ECCC8666B123E9254AF98A423692F919EF4503A` |
| `HX-015` | `D9C2A73400A03C515443A0B0B084B189E4C684C372D14D7F57A768141B9DAF61` |
| `HX-016` | `CF24C769746DCE0FB274F47374B830CA0C63CA198489170903A123BA12BF9DF1` |
| `HX-017` | `9764A192811068199942C543B9A83A2E91B10DEE09361C828816478F4C69087E` |
| `HX-018` | `755286594458C8DB3B2E21A462E03DA15C855B4D9A8BFE6832CEA22D4451E829` |
| `HX-019` | `A904AFDF9D76B5E30E8F1CAF018091F85B40298496E4E315DB7DF6CAA47D79F0` |
| `HX-020` | `D224D88661643238015F4AE306FECB7993361B0804E3B27DE1852DE7026DEC32` |
| `HX-021` | `652846CD98825605C4D992E74616FBFB2572A1A11EA6A5AC53CBFA3523B12DDE` |
| `HX-022` | `F6A5A08F27FAC0791BFA09957781A63E84B477CC9A885A6912118EB8B8C188E1` |
| `HX-023` | `BF1A558F2803067739E80D2B735C016A7DE8CD7CEC371E612B93BD376D9B906F` |
| `HX-024` | `FE84C3504C0DC2D423A5EB43D834A97659A530BD134BDC65D2234EF3222F1F58` |
| `HX-025` | `7472DC7FD67520765479CFBAA056DFBB6BACB79757BFB72E5C267A191CF65DE7` |
| `HX-026` | `B4EFDB0D1AA6FD0931F9424B7116A3CC486F30280AA10CE2B32EA15EAA46C53A` |
| `HX-027` | `CD9E3C14A0E54B1B66BEB642495A062BE828BF398CCFBCF3E8454C0A2BD77575` |
| `HX-028` | `274C6A45FFDF370FB84BACCE8B17596B6640C64748813C781238C565448F3F06` |
| `HX-029` | `11FD3EBFA5B16C0AB21819ABCCC6B219E44578A3CC8B268F3026B5384C003884` |
| `HX-030` | `F55A91B4D68758823452CAE44F71A8428D3F93EF4F8B692DBD095AEA7031949D` |
| `HX-031` | `49C0B3B5A88769B7F09A1C55C2DDCB3F36460E8942181BE618582B5945E94530` |
| `HX-032` | `B10B41FC470BF7D5FD66FECE862C02733DF8F85B2CA34F38DE3EC0325FC8FE79` |
| `HX-033` | `28D9F3BAD2960D9712ED7D1752F623A5CAFD12FE8582DE4CBCE25EDAECE6B352` |
| `HX-034` | `5C6DBB46DD99652A13B7EABD6F7ABD014D673EFFBDD4FC55C3867D3E10FD236A` |
| `HX-035` | `6A684D5E7385752D88C1E447688AB10FE05837192B9189282F915CFC308A62A3` |
| `HX-036` | `2DC2B8FF3D444F6CDB0D1A57796EC6C84755F55F05E142DF3F10655491C85C5C` |
| `HX-037` | `25C9DB5CB8A4D452D7F0C27C0F398C61C8F477443EF5F3CCCE40FA615A8213EB` |
| `HX-038` | `80E8840CD08E708AAE682B3B26594288C8E18CE06FCAAE75C9FD4B778B750AE0` |
| `HX-039` | `CEAB2898224042442DC565228766E456E8FED16DE02F65E76BB647860CE73FE8` |
| `HX-040` | `C08A68C944F799725509C2CF29E835CA970E09E4CAFD097F42C150E354567BC3` |
| `HX-041` | `207CFB570EA1396FBAC0CD616ECD05163D4F75909288B3BAE9E577CFAE3F7C47` |
| `HX-042` | `65B02125A5889F4458F02EF1F4215B0B1C440E9405C8AC19842FFAEC298F359A` |
| `HX-043` | `88435F92DAE213221B8833FFFB60C40AF0FB3DF724F27EB19B1FAA168C199227` |
| `HX-044` | `5514F525BECABF384E10628A7EC6110945B464917192B2FE45A027C8EED5F3D1` |
| `HX-045` | `17D86543EEFD7A58C4CAD5F3735D7F17A8720951B1A576A095B2F56971E2F7A6` |
| `HX-046` | `A49546B1FAC3EE61E83AB853F8FE1AAD3B9BF084F661C39AD46C16D9E795FBDF` |
| `HX-047` | `75B70AB8AAD553B260FD1B5AFA7BAA3B70F2F2BD44344B49EDB4DB139D352DCA` |
| `HX-048` | `4B6911CBB7CF3E27A2FD5EC00E7DA7BBBA4848F620EE03EBB48C4A78D1E80B59` |
| `HX-049` | `049DB9D1064DE3216F5B38AA8D7A0DD39E9A03450E7D66DAB709ADF0EF0B01A3` |
| `HX-050` | `A389085B5E3A67A1F5B3BE36EF7B271BA3D5DB62742390C00AB2B85F6DF695B0` |
| `HX-051` | `72C8405C5A4E378F6EBF698D513CB2361751318831436F6D52E0EB7221563E77` |
| `HX-052` | `3BA6E02F38227044FB0F72DEF2448326AB74BF1F1FA0CB49C62F39E3A181D841` |
| `HX-053` | `A017FC99F3F9DB43388A6A4B4D2056083523F46C920BF62AF4817557112714B8` |
| `HX-054` | `D05966302DD252635D7E6CDD0D009B7D4AB759AF11D992226934B2D7C9A03BF2` |
| `HX-055` | `A0FB8C0385644098333EE600A2F7E15672DE84E86606C9926294803F2AE71953` |
| `HX-056` | `6FB2526CA8DCD2BE8399059878FE7622791BBCC5AB4D8F5EC37E8A29D6E14BD8` |
| `HX-057` | `E9A41B22685F9A3A39588EC38849BA5A76F77CBE65FEB5604C65EB26C5C9B748` |
| `HX-058` | `27010809115279AB6718E5A8D0F029704A5C8467944C0E475409367DF8BC965B` |
| `HX-059` | `680F83CCB0B6E607DAD06A67D838CF9DFB0397BE966A2AB8EE2526F15CBFB993` |
| `HX-060` | `0ED56031123F8A75F493774E041926677FE56BF9D2D45D43E7D03F5A95344E3F` |
| `HX-061` | `D8E334844453A91F596A9B8B0D64827FA304C76B5514839DBB98CA56A0653AD5` |
| `HX-062` | `59CD5693E950D570CCAAE45BD3132FA1E93E262E2B43EF3C26BC8029DC831C1E` |
| `HX-063` | `EB62D706B483AAEAE3684ADACCC238F547968CFCF2C08614194B4481F1ADFF79` |
| `HX-064` | `DC421BB84C39E399CDE5FFF965655CBC9B5D4E41CBA83946492D94A34AA7A0E5` |
| `HX-065` | `E309E19C152577CAD2398C3C78D32091EDAFD861159D7006B143F6C0F2F05422` |
| `HX-066` | `CE95853AA15519BCA7A2E33638EA0935DF8995FCD2616B7AAA039BFD10F46252` |
| `HX-067` | `9794B2C73D79986F4A9B8CA8DB661156453AA29F69037A77D71091260C635A67` |
| `HX-068` | `D6CDE42A9012C7B600E7360A3C9052BF448C4F903DCFEC455506820E34229AF7` |
| `HX-069` | `D34FB35EA18012AB07BA7831980CA0E54B6DD1336A9D4C042AC14D8BB9D2B169` |
| `HX-070` | `BF5C6CAEEA9BC2AE51025B64B7E2659165B070C519C00CD5B19715F01358D55C` |

## 12. Pass-0 acceptance audit

- Canonical families: **70**.
- Every family records the eight required axes, frozen disposition, first
  fatal gate and canonical source locus.
- Sentinel records G07, R2-G01–03, R4-O01, R5-O01–06, R6-P01, R7-G01/G02 and
  all Round-1–7 aliases are explicit.
- No disposition is upgraded; process criticism gives no revival credit.
- Historical collection file count and canonical hash are independently
  recomputable.
- Domain frame and Round-8 source ledgers were absent at freeze.

**Pass-0 disposition:** `PASS 0 COMPLETE — HISTORICAL EXCLUSION FROZEN`.

After this barrier, scientific edits or deletions to the manifest are
prohibited.  A later-discovered alias closes the affected new record; it does
not repair or expand this manifest.
