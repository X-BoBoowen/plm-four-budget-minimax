# R5-P04-F0 Native Objective Ledger

Status: source reconstruction completed before theorem derivation  
Cutoff: 2026-08-11  
Claim policy: formulas below are source facts or explicitly labelled reductions; no novelty claim is made.

## 1. Canonical symbols

- `E`: number of experts; `x`: token/input; `p_i(x)`: router softmax probability.
- `h_i(x)=1{i is selected}` for top-1; for top-k the source-specific dispatch indicator is used.
- For a scope cell `s`, `P_i(s)=E[p_i(X)|S=s]` and `f_i(s)=E[h_i(X)|S=s]`.
- `u=(1/E)1` is the uniform expert target.
- Normalization constants are retained because they rescale the critical multiplier even when they do not change geometry.

## 2. Source-by-source reconstruction

### Qiu et al. (2025), *Demons in the Detail*

Router/dispatch: softmax router probabilities followed by top-k sparse dispatch. For a batch of `N_T` tokens,

`P_i=(1/N_T) sum_x p_i(x)`,  
`f_i=(1/N_T) sum_x 1{i selected for x}`.

The standard auxiliary load-balancing loss is

`L_LB = E sum_i f_i P_i`.

For micro-batches/packed sequences `j=1,...,N_P`, the paper writes

`L_micro=(1/N_P) sum_j E sum_i f_i^j P_i^j`.

Its global-batch variant first aggregates routing statistics,

`bar f_i=(1/N_P)sum_j f_i^j`, `bar P_i=(1/N_P)sum_j P_i^j`,

then uses `L_global=E sum_i bar f_i bar P_i`. The hard count `f` is non-differentiable; the paper optimizes through `P`. It does not state an explicit stop-gradient operator in the displayed loss, although the discrete selected-token count has no ordinary derivative. The reported phenomenon is that micro-batch balancing suppresses domain specialization whereas global balancing is looser and improves specialization/performance.

Population analogue for a random scope cell `S`:

`E * E_S <E[h|S],E[p|S]>`, versus `E * <Eh,Ep>` globally.

Exact scope difference:

`E * E_S <E[h|S]-Eh, E[p|S]-Ep>`.

This is a conditional cross-covariance, not a squared variance and not sign-definite in general.

### Guo et al. (2025), *Advancing Expert Specialization for Better MoE*

The baseline is the standard hard-frequency/soft-probability auxiliary loss above. The proposed specialization additions operate on router-score geometry: an inter-expert orthogonality term and a negative within-expert score-variance term (the latter rewards score dispersion rather than balancing conditional means). Thus this work supports the ML phenomenon—auxiliary balancing can interfere with specialization—but does not identify the squared conditional-mean objective used below as the standard Switch/GShard LBL.

### Puigcerver et al. (ICLR 2024), *From Sparse to Soft Mixtures of Experts*

Soft MoE uses two normalized assignment maps: a dispatch matrix obtained by normalizing token-to-slot logits over tokens for each slot, and a combine matrix obtained by normalizing over slots for each token. Slot capacity is balanced by construction. This is smooth but it is not the hard-frequency/soft-probability auxiliary loss, and its normalization couples tokens within the selected scope. It therefore supplies a soft native MoE interface, not an exact reduction to the present conditional-mean square.

### Chen et al. (ICML 2026), *phi-Balancing for Mixture-of-Experts Training*

For a soft router `p_theta(x) in Delta_E`, define the population mean `bar p(theta)=E[p_theta(X)]` and

`L_bal(theta)=phi(bar p(theta))`,

where `phi` is differentiable, symmetric, and strictly convex. Their Euclidean instance is `phi(q)=1/2 ||q||_2^2`. Since `q` lies on the simplex,

`1/2||q||^2 = 1/2||q-u||^2 + 1/(2E)`.

Therefore, after dropping an additive constant and rescaling the external coefficient, Euclidean phi-balancing is exactly squared soft balancing about `u`; it is not an invented proxy. Applying the same source objective separately in each declared scope cell gives

`E_S phi(E[p|S])`,

which is the population counterpart of local/minibatch evaluation analyzed by Chen et al. The paper explicitly distinguishes `E_B phi(p_hat_B)` from `phi(E_B p_hat_B)`, calling the former a local-balancing bias. Its proposed dual method uses a stop-gradient on an exponential-moving-average state; the population primal Euclidean objective itself is differentiable and contains no hard dispatch.

### Switch Transformer (JMLR 2022)

For top-1 routing, Switch uses

`L_aux = alpha E sum_i f_i P_i`,

with `f_i` the hard routed fraction and `P_i` the mean router probability. The source explicitly notes that `f` is non-differentiable while `P` is differentiable. The population scope difference is the hard-soft conditional cross-covariance above.

### GShard (2020/2021)

GShard defines, within a routing group of `S` tokens, hard count `c_e/S` and mean gate value `m_e`, replacing a non-differentiable squared count by a product proportional to `m_e(c_e/S)`. The scope is the routing group. This is again hard-soft bilinear, not squared soft conditional means.

### Expert Choice (NeurIPS 2022)

Each expert selects a fixed top-k number of tokens (`k=nc/E` for capacity factor `c`), so expert load is constrained by construction. There is no identical scope auxiliary loss. This is an access/dispatch alternative, not a source reduction for R5-P04-F0.

### Loss-Free Balancing (2024)

The method adjusts expert-specific routing biases using the previous batch's hard load and avoids an auxiliary balancing gradient. It is stateful and algorithmic; it is neither squared soft balancing nor a fixed population hard-soft objective.

## 3. Objective taxonomy

| Family | Exact form | Differentiable? | Scope difference | Status for F0 |
|---|---|---:|---|---|
| Switch/GShard/Qiu LBL | `E sum_i f_i P_i` | only through `P`; hard `f` discrete | hard-soft conditional cross-covariance | Native, but non-smooth bridge required |
| Euclidean phi-balancing | `1/2||E p||^2` | yes | half conditional-mean variance | Native and exact after constant/scale |
| Local Euclidean phi | `E_S 1/2||E[p|S]||^2` | yes | half conditional-mean variance | Selected native scope formulation |
| Soft MoE slot normalization | two softmax assignment matrices | yes | not a conditional-mean square | Not selected |
| Entropy/KL potentials | `phi(Ep)` with nonquadratic `phi` | yes | conditional Bregman/Jensen gap | Valid wider family, outside this first theorem gate |
| Loss-free bias control | online hard-load feedback | not a static population loss | dynamic/stateful | Outside scope |

## 4. Controlling native reduction

R5-P04-F0 uses

`L_S^sq(g)=E_S ||E[g(X)|S]-u||^2`.

This equals twice the scope-local Euclidean phi-balancing objective minus the constant `1/E`. Hence a coefficient `lambda` in this repository corresponds to `2 lambda` if a source writes `lambda_phi * (1/2)||.||^2`; all theorem thresholds are stated in the repository normalization. The selected object is native to the phi-balancing family, while the harder Switch/GShard/Qiu objective remains a separate, explicitly rejected fork.

## 5. Scope/specialization interpretation boundary

The source-backed observation is that local/micro balancing can inhibit specialization. The formal result sought here concerns a population objective and an observable routing-mean order parameter. It does not claim to model hard top-k training dynamics, throughput, proper-expert recovery, or large-model performance.
