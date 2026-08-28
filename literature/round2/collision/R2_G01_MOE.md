# R2-G01 — MoE Causal-Proxy Boundary Collision Audit

## Terminal audit result

**Disposition:** `DEMOTE-NOT-THEORY`

**Theory identity:** failed Gate G01-A.  The record supports a potentially
useful empirical causal audit, but no stable low-compute theorem identity
survives once routing sparsity, causal substitutability, intervention semantics
and balance scope are separated.

Evidence labels below are `PEER-REVIEWED FULL TEXT`, `PREPRINT FULL TEXT`,
`METADATA ONLY`, `EXACT FINITE DERIVATION`, and `OUR INFERENCE`.  No
abstract-only or search non-result is used to close the record.

## Gate G01-A — minimal object and failure

Use the dictionary's finite MoE and fix a proxy `q_e`, compensation rule `rho`,
and target

`Delta_e(rho)=E[ell(f^{do(-e,rho)}(X),Y)-ell(f(X),Y)]`.

The contemplated boundary would have to say, over a declared model/distribution
class, when `q_e` uniformly calibrates or ranks `Delta_e(rho)` as a function of
an independently observable redundancy quantity and a fixed balance protocol.
It would exclude the erroneous inference “frequently routed implies causally
necessary” and provide both a positive and a negative quantified regime.

This minimal statement does not have a stable assumption class:

1. `k/E` is an activation ratio, not functional redundancy.
2. Functional substitutability is intervention- and token-dependent.  Defining
   the regime with the same ablation target that must be predicted is circular.
3. Zeroing, masking with renormalization, route replacement, expert-output
   patching and family ablation define different `Delta` values.
4. Balance scope changes training and hence the learned router, representation
   and expert functions; it is not an isolated coordinate of a fixed causal
   model.
5. With no link from router observables to expert functions, two finite MoEs can
   share the router, `E`, `k`, balance protocol and every routing proxy while
   their fallback expert outputs—and therefore `Delta_e(rho)`—differ
   arbitrarily.  This is an exact finite non-identification argument, not a
   search non-result.

Thus a uniform positive implication requires additional architectural or
function-class assumptions.  The inspected positive regime obtains them by
constructing rank-1 experts and transparent geometry; it does not derive them
from redundancy or balance scope.  Without those assumptions the strongest
statement is the standard redundancy/overdetermination warning.  With them,
the object is no longer the mapped cross-architecture boundary.

### Seven required identity questions

| Question | Verdict |
|---|---|
| routing proxy | routing frequency/mass, gate weight, activation norm or declared geometry statistic |
| causal intervention | fixed zeroing, router masking/renormalization, route replacement, patch, or family ablation; never pooled |
| prediction target | predeclared calibration/ranking against the matching loss/output contrast |
| redundancy/substitutability | `k/E` only measures selection sparsity; functional substitutability needs coalition/replacement interventions |
| boundary quantifiers | no defensible common model/distribution class was present in the mapped record |
| wrong inference excluded | routing load or specialization alone licenses causal importance/pruning |
| contribution beyond a grid | none remains without adding a new router-to-function structural assumption |

The direction is therefore an **empirical interpretability audit**, not a
low-compute theory paper.  Its minimum credible evidence would include multiple
large released MoEs and coalition-sensitive interventions; that evidence would
be core, not supplemental.

## Gate G01-B — field-level mandatory comparisons

### Salomone, Gandhi and Asaria — measurement-controlled modularity

**Source:** *How Modular Is a Frontier Mixture-of-Experts? A Pre-registered
Causal Test in Which Apparent Expert Modularity Mostly Dissolves*, 2026,
arXiv:2606.25092v1, `PREPRINT FULL TEXT`.  Inspected Method §§3.1--3.5,
Results §§4.1--4.6 and Limitations §6 at
<https://arxiv.org/html/2606.25092>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | finite top-`k` MoE plus proxy | Command A+, routing atlas, six routing-defined families | same routing-to-intervention setup, family rather than singleton target |
| Observable information | routing traces and fixed training protocol | routing lift on frozen probe corpus | same observational family |
| Intervention | fixed expert removal/compensation | mask 16 experts, renormalize, compare size-matched null | exact named member of our intervention family |
| Quantifiers | model/distribution class and positive/negative regimes | six preregistered hypotheses, four metrics, two corpora | finite protocol; no class-wide boundary |
| Assumptions | observable redundancy and fixed target | axes/metrics identify capabilities; family is candidate mediator | does not isolate redundancy/balance |
| Conclusion | proxy-validity boundary | 1/6 robust modules; routing mass predicts neither importance nor selectivity | already supplies controlled negative and one positive observation |
| Computational access | low-compute finite model | full routing plus under 30 B200-hours and BF16 A100 run | violates low-compute core-evidence gate |
| Theorem/lemma number | none proposed | Method §3 decision rule; Table 1; §4.6 | empirical protocol, no theorem |
| Residual difference | architecture-level cause of validity | single-model base-rate claim explicitly not made (§6) | residual is a multi-model causal audit, not a theory object |
| Why residual matters | change evidential license | source already requires corpus/metric/statistical controls | residual does not establish paper-level theoretical identity |

### Ternovtsii and Bilak — constructed positive causal-control regime

**Source:** *Geometric Routing Enables Causal Expert Control in Mixture of
Experts*, 2026, arXiv:2604.14434v1, `PREPRINT FULL TEXT`.  Inspected Background
§2, causal interventions §8, cross-routing §11 and limitations at
<https://arxiv.org/html/2604.14434>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | ordinary finite MoE class | 76--84M ST-MoE with 1,024 rank-1 experts/layer and top-4 routing | specially constructed positive class |
| Observable information | routing proxies | weights, centroids, activations and semantic dictionary | strictly richer than generic routing summaries |
| Intervention | native fixed ablation/control | knockout, centroid steering, suppression and output-vector surgery | direct causal target family |
| Quantifiers | boundary over redundancy/balance | 8,192 experts, 10 categories, finite prompts | no redundancy/balance sweep |
| Assumptions | no secret monosemanticity oracle | rank-1 architecture provides read/write directions | strong structural assumption creates positive regime |
| Conclusion | when proxies predict causal effect | interpretable, steerable experts with large effects | positive existence, not necessity/sufficiency |
| Computational access | CPU-scale decisive evidence | small training and full weights/interventions | scale is bounded, but training/architecture is specialized |
| Theorem/lemma number | none proposed | §§8--11 protocols; §12 limitations | empirical causal study |
| Residual difference | general boundary | full-rank/production generalization disclaimed | residual would require cross-architecture evidence |
| Why residual matters | general license for proxies | source licenses its transparent rank-1 object | does not rescue generic theorem identity |

### Hu et al. — interventional CEI used as routing signal

**Source:** *Awakening Dormant Experts: Counterfactual Routing to Mitigate MoE
Hallucinations*, ACL 2026 Long Paper / arXiv:2604.14246v2,
`PEER-REVIEWED FULL TEXT`.  Inspected §§3.1--3.3, Tables 1--3 and Appendix
A.1/A.3 at <https://arxiv.org/html/2604.14246>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | proxy from ordinary traces | three released MoEs plus hard-token calibration set | released-model intervention setting |
| Observable information | non-interventional proxy | router scores plus cached virtual-ablation CEI | CEI already observes intervention target |
| Intervention | expert removal or rerouting | virtual ablation then constant-count reallocation | direct counterfactual routing |
| Quantifiers | regime characterization | three MoEs, six benchmarks, 1,000 calibration tokens | finite engineering scope |
| Assumptions | proxy predicts target without circularity | high-NLL tokens reflect long-tail knowledge; CEI transfers | interventional calibration is assumed transferable |
| Conclusion | validity boundary | factual accuracy improves about 3.1% | method result, not boundary |
| Computational access | ordinary forward plus evaluation-only ablation | many offline virtual ablations | causal proxy is expensive and interventional |
| Theorem/lemma number | none proposed | §3.2.3 CEI; Appendix RKI approximation | approximate derivation, no necessary/sufficient result |
| Residual difference | observational proxy regime | redundancy and balance scope not varied | gap remains empirical and causal target is already occupied |
| Why residual matters | cheap evidence license | CEI shows the value of paying for intervention | undercuts a routing-only theory premise |

### Zhou et al. — Expert Choice routing

**Source:** *Mixture-of-Experts with Expert Choice Routing*, NeurIPS 2022,
`PEER-REVIEWED FULL TEXT`.  Inspected §§3.1--3.4, §§4.2--4.7 and §6 at
<https://proceedings.neurips.cc/paper_files/paper/2022/file/2f00ecd787b432c1d36f3de9800728eb-Paper-Conference.pdf>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | token-choice top-`k` with balance scope | experts select fixed-capacity token buckets | different assignment operator |
| Observable information | token router traces | full batch token--expert score matrix | needs simultaneous batch visibility |
| Intervention | ablation for causal target | replace routing mechanism during training | training intervention, not expert ablation |
| Quantifiers | balance-scope boundary | 16--128 experts, capacity factor 0.5--2 | capacity and architecture finite sweep |
| Assumptions | autoregressive/native evaluation | batched tokens, including future tokens, available | not immediately autoregressive (§6) |
| Conclusion | balance affects proxy validity | perfect load balance and empirical training gains | balance not causal importance |
| Computational access | encoded finite MoE | large pretraining | not low-compute decisive evidence |
| Theorem/lemma number | none proposed | Method §3.2, capacity ablation §4.7 | algorithm/experiments |
| Residual difference | one scalar balance-scope coordinate | balance mechanism changes routing semantics | invalidates silent scalarization |
| Why residual matters | isolate cause | multiple categorical routing mechanisms must be separated | increases, rather than resolves, identity burden |

### Engmann et al. — closest proxy-to-ablation object

**Source:** *From Observation to Intervention: A Causal Audit of Expert
Importance in Mixture-of-Experts Models*, 2026, arXiv:2606.10703v2,
`PREPRINT FULL TEXT`.  Inspected Definition 2.1, §§2--4, progressive-ablation
protocol and appendices at <https://arxiv.org/html/2606.10703>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | proxy vector and expert effects | four population metrics across five layers/three MoEs | almost exact proxy object |
| Observable information | routing/activation traces | population summaries plus token gate-weight control | exact observable family |
| Intervention | fixed singleton ablation | zero highest/lowest active expert; progressive 1--7/8 OLMoE removal | one named intervention plus redundancy stress |
| Quantifiers | model-class boundary | 60 cells, 200 tokens/cell, corrected tests | finite high-redundancy sample |
| Assumptions | target is declared | singleton loss increase is functional importance | target is low-recall under overdetermination |
| Conclusion | positive/negative validity regimes | no population proxy valid; one final-layer token signal; strong redundancy | closest negative result |
| Computational access | low-compute core | three released MoEs and ablation access | model inference is core evidence |
| Theorem/lemma number | none proposed | Definition 2.1 and §§3--4 protocols | empirical counterexample, not general theorem |
| Residual difference | low-redundancy positive theorem | source leaves low-redundancy scope open | only an empirical opening until redundancy is noncircular |
| Why residual matters | identify when cheap metrics work | potentially useful experimentally | insufficient for current theory identity |

### Yoon et al. — token-conditional positive/negative regimes

**Source:** *When Are Experts Misrouted?*, 2026, arXiv:2605.07260v1,
`PREPRINT FULL TEXT`.  Inspected §§3.1--3.3, equations 3--5 in §4, EPO §5 and
limitations at <https://arxiv.org/html/2605.07260>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | routing proxy versus counterfactual route | realized-token probability over 33 equal-compute route candidates | route-level instead of expert-level target |
| Observable information | ordinary proxy | top-32 router pool plus repeated alternative-route evaluations | counterfactual evaluation is richer |
| Intervention | expert ablation | replace one token-layer route | equal-compute route counterfactual |
| Quantifiers | redundancy/balance regimes | four MoEs, layers/domains, confident/ambiguous/fragile tokens | regimes indexed by token difficulty |
| Assumptions | fixed loss target | verified-correct trajectories and local token probability | local route-quality interpretation |
| Conclusion | validity boundary | router aligns on confident tokens, fails on fragile; aggregate LBL lacks signal | already supplies quantified positive/negative regimes |
| Computational access | low-compute finite | numerous route evaluations on released MoEs | expensive but native |
| Theorem/lemma number | none proposed | §4 equations 3--5; §5 EPO | exact gradient blind spot plus empirical regimes |
| Residual difference | regimes indexed by redundancy/balance | source uses token fragility | different index, same evidence story |
| Why residual matters | causal mechanism | would need an independent theorem class | narrative difference alone cannot sustain identity |

### Qiu et al. — balance-scope axis

**Source:** *Demons in the Detail: On Implementing Load Balancing Loss for
Training Specialized Mixture-of-Expert Models*, ACL 2025 Long Paper,
`PEER-REVIEWED FULL TEXT`.  Inspected equations 2--6, Tables 1--2 and §§4--5 at
<https://aclanthology.org/2025.acl-long.249.pdf>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | fixed MoE plus balance scope | LBL `E sum_i f_i P_i` with local/global estimation | exact balance-scope operationalization |
| Observable information | training protocol and routing | cross-device counts and domain-labeled routing | fully observable during training |
| Intervention | compare balance scope then causal ablation | synchronize/buffer `f_i` from microbatch to global batch | changes learned model; no causal target |
| Quantifiers | matched positive/negative regime | batches 2--1,024, models 3.4B--43B, 120B--400B tokens | large empirical sweep |
| Assumptions | causal target fixed | domain-frequency separation indicates specialization | observational assumption |
| Conclusion | proxy-validity boundary | global scope improves perplexity and frequency separation | occupies scope axis, not causal bridge |
| Computational access | low-compute theory object | frontier-scale training | fatal compute dependence for core claim |
| Theorem/lemma number | none proposed | equations 2--6 and experimental protocol | no theorem-level causal result |
| Residual difference | ablation calibration after scope change | not tested | would require new large-scale causal audit |
| Why residual matters | evidence license | possibly useful empirically | no low-compute theoretical route supplied |

### Guo et al. — specialization objectives

**Source:** *Advancing Expert Specialization for Better MoE*, NeurIPS 2025
Oral, `PEER-REVIEWED FULL TEXT`.  Inspected §2.2, §§3.1--3.2, Lemmas 1--2 and
experiments at <https://arxiv.org/html/2505.22323>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | routing proxy and causal effect | output-overlap and router-variance specialization metrics | proxy-only object |
| Observable information | forward traces | outputs, scores, labels | richer task-labeled traces |
| Intervention | expert ablation | LoRA post-training with orthogonality/variance losses | training-objective intervention |
| Quantifiers | model-class boundary | several MoEs and 11 tasks | finite empirical |
| Assumptions | proxy must predict causal effect | orthogonal outputs/diverse routing are useful specialization | no causal calibration |
| Conclusion | when proxy is valid | metrics and downstream performance improve | generic specialization method occupied |
| Computational access | CPU decisive object | post-training and task suite | significant model compute |
| Theorem/lemma number | none proposed | Lemmas 1--2 prove objective compatibility/existence only | no proxy-to-ablation lemma |
| Residual difference | causal validity | entirely unproved | residual is empirical confirmation |
| Why residual matters | pruning/interpretability license | source does not license it | not enough to create theory identity |

### Wang, Hayou and Nalisnick — closest theorem-shaped mechanism

**Source:** *The Myth of Expert Specialization in MoEs: Why Routing Reflects
Geometry, Not Necessarily Domain Expertise*, 2026, arXiv:2604.09780v1,
`PREPRINT FULL TEXT`.  Inspected Proposition 1, Appendix Lemma 2 and §§4--6 at
<https://arxiv.org/html/2604.09780>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | router proxy, balance and expert effects | linear router `P`, hidden-state matrix `H`, simplified balance loss | same observational router layer, no expert functions |
| Observable information | routing and activations | full hidden states and router weights | observable with hooks |
| Intervention | ablation target | model/loss comparisons, mostly observational | lacks causal expert intervention |
| Quantifiers | boundary over model class | finite matrix bound and five-MoE checks | theorem only on geometry/logits |
| Assumptions | router-to-function bridge | low residual energy; centered correlated states; small logits | no bridge to expert output causal effect |
| Conclusion | proxy-validity characterization | similar hidden states imply similar logits; near-minimizing LBL suppresses shared directions | explains what routing measures |
| Computational access | low-compute algebra | finite matrices plus empirical models | theory portion is low compute |
| Theorem/lemma number | none proposed | Proposition 1; Appendix Lemma 2 | nearest mathematical collision |
| Residual difference | geometry-to-ablation implication | not supplied | exactly the missing additional structural breakthrough |
| Why residual matters | distinguish route from function | source already shows the distinction | bridge is not present in mapped formulation |

### Cross-community causal-redundancy collision

**Source:** Aaron Mueller, *Missed Causes and Ambiguous Effects:
Counterfactuals Pose Challenges for Interpreting Neural Networks*, 2024,
arXiv:2407.04690, `PREPRINT FULL TEXT`.  Inspected §§2--5, especially §4, at
<https://arxiv.org/html/2407.04690>.

| Field | Our contemplated formulation | Prior result | Exact mapping / mismatch |
|---|---|---|---|
| Object and input | MoE experts as causal mediators | general neural components as mediators | MoE is a specialization |
| Observable information | forward traces plus ablations | counterfactual component interventions | same causal access class |
| Intervention | singleton/family removal | zero, mean, patch and coalition interventions | strictly broader intervention analysis |
| Quantifiers | model class and redundancy regime | general overdetermined/preemptive systems | general causal argument |
| Assumptions | singleton effect is target | redundant/preemptive pathways may exist | directly attacks target invariance |
| Conclusion | proxy predicts importance | singleton ablation has low recall for redundant causes | standard reduction closes generic necessity claim |
| Computational access | finite interventions | potentially combinatorial coalitions | explains why cheap oracle is inadequate |
| Theorem/lemma number | none proposed | §4 overdetermination analysis | conceptual/formal causal reduction |
| Residual difference | MoE-specific boundary | no balance-scope analysis | application label does not repair oracle problem |
| Why residual matters | causal pruning | requires coalition-aware target | changes the object rather than preserving R2-G01 |

## Citation and formulation edges

- Expert Choice → Qiu/Guo: balance mechanism is categorical, not one scalar.
- Qiu → Wang: Wang's small-logit shared-direction lemma explains local-balance
  homogenization.
- Engmann → Salomone: singleton proxy failure is extended to preregistered
  family ablation and measurement sensitivity.
- Mueller → Engmann/Salomone: redundancy makes singleton removal a low-recall
  causal diagnostic; family/null controls only partly address this.
- Yoon ↔ Hu: both use counterfactual route quality on hard tokens, with Hu
  caching ablation-derived CEI and Yoon sampling equal-compute alternatives.
- Wang ↔ Geometric Routing: router geometry is not generic expertise, while a
  rank-1 architecture can manufacture an inspectable positive regime.
- Salomone ↔ Geometric Routing: negative and positive causal regimes are
  already empirically visible but differ in architecture, scale and protocol,
  not a single redundancy coordinate.

## Fatal gates triggered

- the contemplated contribution reduces to a correlation/phase grid once the
  unsupported router-to-function implication is removed;
- positive and negative causal regimes are already substantially exhibited;
- functional redundancy is interventional/circular, while `k/E` is not it;
- the general theorem is no more specific than causal overdetermination;
- minimum credible cross-model evidence requires large released-model compute;
- released-model confirmation would be core evidence;
- the strongest paper identity remains empirical interpretability.

## Reviewer-2 terminal attack

The proposed independent variable is not defined.  `k/E` measures how many
experts are selected, not whether experts substitute for one another, while
singleton ablation measures marginal necessity exactly where redundant causes
make marginal necessity misleading.  Balance scope changes the learned model
rather than holding the causal system fixed.  Identical routers can coexist
with arbitrary expert functions and ablation effects; without a new structural
assumption there is no positive theorem, and with such an assumption Wang,
Yoon and the rank-1 positive construction already occupy the natural pieces.
The remaining deliverable is a GPU-heavy multi-model causal audit.

Accordingly, `R2-G01` is demoted under its original ID.  No replacement
formulation is generated in this phase.
