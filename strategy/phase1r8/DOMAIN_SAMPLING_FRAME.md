# Phase 1R8 Domain Sampling Frame

**Status:** `FROZEN AFTER PASS 0 AND BEFORE ANY ROUND-8 QUERY`  
**Frame version:** `R8-DSF-v1`  
**Historical manifest:** `R8-HX-v1`, SHA-256 recorded in D-0061  
**Current/arXiv window:** `2025-01-01` through `2026-08-09`, inclusive  
**Registered domains:** four.  Four is a coverage frame, not a survivor quota.

## 1. Common query and source rules

For each domain exactly two formulation families are frozen:

- **F1 — native problem/phenomenon formulation**;
- **F2 — interface/decision formulation**.

Each domain has at most four nontransferable query batches:

1. Q1: current-window F1;
2. Q2: current-window F2;
3. Q3: backward ancestor route using the frozen F1/F2 vocabulary;
4. Q4: current/forward venue route using the same vocabulary.

Relevant venue families are official ICLR/OpenReview, ICML/PMLR, NeurIPS,
COLT/PMLR, AISTATS/PMLR and primary arXiv versions.  Official proceedings or
primary arXiv full text is required.  Search results, snippets, abstracts,
blogs and citation counts cannot support a lead.

Per domain: at most eight distinct primary full texts opened, three admitted
source leads and two complete Object Cards.  A primary full text is counted
when its substantive HTML/PDF/arXiv text is opened beyond metadata/abstract.
Source IDs follow first-opened full-text order.  A lead is admitted at the first
moment all mandatory source fields and one exact locus are verified; later
prestige or apparent theorem promise cannot reorder it.  After three leads,
later works are `CAP REACHED — NO INFERENCE`.  Unused budget is not transferred.

Search non-hit and inaccessible text give zero evidence.  No domain, query
family, window, route, budget or ordering may be changed after this barrier.

## 2. `R8-D01` — federated learning under nonadversarial partial participation

### Native stratum

- **Learner/input:** server algorithm, sampled client identities/messages and
  local stochastic updates from heterogeneous client datasets.
- **Interaction/feedback:** repeated server selection, local computation and
  aggregation; availability/participation may be nonuniform but is not
  Byzantine.
- **Target:** declared population or client-weighted risk/convergence under the
  actual participation process.
- **Unavailable:** unsampled local data, counterfactual client updates,
  population gradients and adversary labels unless explicitly supplied.

### Historical eight-axis distinction

Closest family is `HX-030` (Byzantine heterogeneity).  The problem, interaction
and object differ materially: this stratum has honest but unavailable or
selection-biased clients, not corrupted messages; the target is bias/
convergence under participation, not Byzantine breakdown; candidate
mathematics must concern sampling/availability rather than adversarial robust
aggregation.  Any lead that reintroduces adversarial clients or merely redraws
the known heterogeneity frontier closes as historical reopening/collision.

### Frozen query formulations

- **F1:** `federated learning partial client participation availability bias convergence lower bound`
- **F2:** `federated learning client sampling endogenous participation target risk minimax`

### Query batches

- `R8-D01-Q1`: F1 plus `2025 2026 arXiv ICLR ICML NeurIPS COLT`.
- `R8-D01-Q2`: F2 plus `2025 2026 arXiv ICLR ICML NeurIPS COLT`.
- `R8-D01-Q3`: F1/F2 plus `foundational nonuniform client sampling partial participation theorem`.
- `R8-D01-Q4`: F1/F2 restricted to official current-window venue/arXiv pages.

### Stop

Stop at three admitted leads, eight opened primary texts, direct same-object
occupation, all remaining leads requiring counterfactual client data, or Q4
completion.

## 3. `R8-D02` — one-shot dataset condensation for a declared training algorithm

### Native stratum

- **Learner/input:** finite labeled training dataset, declared condensation
  algorithm and downstream training algorithm/hyperparameter class.
- **Interaction/feedback:** one-shot construction of a small synthetic/weighted
  set followed by declared downstream training; no recursive self-generation.
- **Target:** difference in downstream empirical/population risk or learned
  predictor between full and condensed data under declared access.
- **Unavailable:** unknown future tasks, arbitrary downstream algorithms,
  population labels and oracle optimum unless explicitly part of the source.

### Historical eight-axis distinction

Closest family is `HX-014` (recursive synthetic filtering/tail collapse).  This
stratum is a one-shot data-compression/training interface; it has no recursive
generated-data distribution, verifier or tail-retention target.  Its object is
the condensed data/training map and its falsifier must compare the same
declared downstream learner.  Any recursive-collapse or universal-across-all-
learners formulation closes.

### Frozen query formulations

- **F1:** `dataset distillation theoretical guarantee condensation training algorithm`
- **F2:** `synthetic coreset downstream training loss sample complexity exact learner access`

### Query batches

- `R8-D02-Q1`: F1 plus `2025 2026 arXiv ICLR ICML NeurIPS COLT`.
- `R8-D02-Q2`: F2 plus `2025 2026 arXiv ICLR ICML NeurIPS COLT`.
- `R8-D02-Q3`: F1/F2 plus `foundational dataset condensation coreset theory bilevel`.
- `R8-D02-Q4`: F1/F2 restricted to official current-window venue/arXiv pages.

### Stop

Stop at three admitted leads, eight opened primary texts, a reduction to a
standard coreset theorem with the same downstream learner, hidden future-task
oracle for all remaining leads, or Q4 completion.

## 4. `R8-D03` — budgeted adaptive causal intervention design

### Native stratum

- **Learner/input:** observational data plus a declared finite intervention
  menu/budget and the interventional samples returned after each choice.
- **Interaction/feedback:** adaptive intervention selection followed by causal
  data; source timing and allowed targets are explicit.
- **Target:** causal graph/effect/query identification error or sample cost
  under the declared intervention interface.
- **Unavailable:** latent causal graph, unqueried interventional distributions,
  future outcomes and unrestricted intervention oracle.

### Historical eight-axis distinction

Closest family is `HX-029` (performative prediction/intervention rank).  Here
the learner deliberately queries a causal system to identify a causal target;
the prediction decision does not endogenously redefine the deployment
distribution or a stable performative comparator.  The object is an adaptive
experimental design/causal equivalence class, not a hidden response
decomposition.  Generic rank identifiability or arbitrary unobserved-confounder
no-free-lunch leads close.

### Frozen query formulations

- **F1:** `causal discovery adaptive intervention budget sample complexity theory`
- **F2:** `active causal learning unknown graph interventional queries minimax decision`

### Query batches

- `R8-D03-Q1`: F1 plus `2025 2026 arXiv ICLR ICML NeurIPS COLT`.
- `R8-D03-Q2`: F2 plus `2025 2026 arXiv ICLR ICML NeurIPS COLT`.
- `R8-D03-Q3`: F1/F2 plus `foundational active causal discovery intervention design theorem`.
- `R8-D03-Q4`: F1/F2 restricted to official current-window venue/arXiv pages.

### Stop

Stop at three admitted leads, eight opened primary texts, all remaining claims
requiring unrestricted interventions/latent labels, direct occupation of the
same intervention menu and target, or Q4 completion.

## 5. `R8-D04` — post-training quantization with calibration-only access

### Native stratum

- **Learner/input:** fixed pretrained checkpoint/architecture, declared
  quantization family and a bounded calibration dataset.
- **Interaction/feedback:** no weight training trajectory; choose/fit the
  compressed checkpoint from calibration activations/losses, then evaluate the
  same declared prediction target.
- **Target:** compression-induced loss/risk or function discrepancy under the
  declared calibration/deployment distribution.
- **Unavailable:** full training data, retraining trajectory, hidden test
  labels, oracle bit allocation and post-hoc exhaustive deployment sweep.

### Historical eight-axis distinction

Closest families are `HX-038` (iteration-level AdamW state precision) and
`HX-020` (PEFT rank/bit/sparsity allocation).  This stratum freezes a trained
function and studies static post-training weights/activations under a declared
calibration sample; it has no optimizer-state recursion and cannot use a hidden
downstream/hardware sweep.  Any state-precision separatrix or oracle allocation
lead closes.

### Frozen query formulations

- **F1:** `post-training quantization theory calibration data generalization error`
- **F2:** `neural network compression calibration-only access risk lower bound quantization`

### Query batches

- `R8-D04-Q1`: F1 plus `2025 2026 arXiv ICLR ICML NeurIPS COLT`.
- `R8-D04-Q2`: F2 plus `2025 2026 arXiv ICLR ICML NeurIPS COLT`.
- `R8-D04-Q3`: F1/F2 plus `foundational post-training quantization calibration theorem`.
- `R8-D04-Q4`: F1/F2 restricted to official current-window venue/arXiv pages.

### Stop

Stop at three admitted leads, eight opened primary texts, all remaining targets
requiring hidden test labels/exhaustive sweeps, direct same-object theorem
occupation, or Q4 completion.

## 6. Pairwise native distinction

| Axis | D01 | D02 | D03 | D04 |
|---|---|---|---|---|
| Native input | distributed client messages | static labeled dataset | observational plus queried interventions | pretrained checkpoint plus calibration set |
| Feedback/order | repeated participation/aggregation | one-shot condense then train | adaptive query then interventional sample | calibration then static compression |
| Target | client-weighted/population risk | full-versus-condensed training outcome | causal identification/sample cost | compression-induced loss/function error |
| Mathematical object class | participation-weighted stochastic process | data-summary/training map | causal equivalence/experiment design | quantized function/calibration map |

No pair differs only by topic label.

## 7. Frame acceptance and barrier

- Four defensible strata exist; the evidence-deficit stop is not triggered.
- Each stratum has distinct input, interaction/feedback and target.
- Each has an explicit closest historical family and non-equivalence boundary.
- Exactly two formulation families, four query batches, current window,
  venues, ancestor/current routes, budgets, ordering and stops are frozen.
- No Round-8 query result was observed before this frame.

After hashing, no field may be edited and no fifth domain or replacement query
may be added.
