# PMOE-C0 Source-Theorem Reconstruction

## 1. Primary source and audit status

- **Source:** Mohammed Nowaz Rabbani Chowdhury, Shuai Zhang, Meng Wang,
  Sijia Liu, and Pin-Yu Chen, *Patch-level Routing in Mixture-of-Experts is
  Provably Sample-efficient for Convolutional Neural Networks*, ICML 2023.
- **Primary locator:** PMLR 202:6074--6114; source PDF independently reread in
  PMOE-C0.
- **Status:** source reconstruction, not a theorem repair and not a new
  formulation.

## 2. Data and access model

Section 3 and Section 4.2 define `N` i.i.d. samples from an unknown
distribution `D`. An input has `n` disjoint unit-vector patches in `R^d` and a
binary label. Exactly one patch is the discriminative vector `o_1` for class
`+1` or `o_2` for class `-1`; the other `n-1` patches lie in `p` disjoint
class-irrelevant pattern sets and have the same distribution across classes.
The source assumes

`<o_1,o_2> = delta_d in (-1,1)` and
`|<o_i,q>| <= delta_r` for every irrelevant pattern `q`,

with each irrelevant set contained in a ball of the stated diameter. It sets
`delta = 1/(1-max(delta_d^2,delta_r^2))`. The source also defines `l_*` for
the separate-training result, but Theorem 4.5 does not state `l >= l_*`.

## 3. Native pMoE model

For expert `s in [k]`, a trainable router kernel `w_s` scores patch `j` by
`g_{j,s}(x)=<w_s,x^(j)>` and selects a top-`l` index set `J_s(w_s,x)`, with
`l<n`. Expert `s` contains `m/k` ReLU neurons with hidden weights `w_{r,s}`
and fixed output weights `a_{r,s}`. Equation (1) is the sum over experts,
neurons, and routed patches of

`a_{r,s} ReLU(<w_{r,s},x^(j)>) G_{j,s}(w_s,x)`.

The output weights are drawn i.i.d. `N(0,1)` and then frozen. Router kernels
use Equation (7)'s small isotropic Gaussian initialization; hidden expert
weights use Equation (8)'s `N(0,I_d/m)` initialization.

### Equation (4) inconsistency

The PDF prints the joint-training gate as

`G_{j,s}=exp(g_{j,s}) / sum_{i in J_s} g_{i,s}`.

This is not a normalized softmax. Appendix H.1 explicitly uses
`sum_{j in J_s} G_{j,s}=1`, and Appendix N, Equation (26), uses the standard
softmax derivative involving `G_{j,s}G_{i,s}`. The intended denominator is
therefore inferable as `sum_i exp(g_{i,s})`, but the printed source is
internally inconsistent. PMOE-C0 records the inconsistency and does not
silently treat the printed formula as a valid normalized gate.

### Top-`l` ties

The source defines `J_s` as the indices of the top-`l` scores. It gives no
deterministic, random, or set-valued tie rule. Thus the joint update map is not
fully specified on score-tie boundaries.

## 4. Joint SGD

Section 3.2 and Algorithm 2 update every router kernel `w_s` and every expert
hidden weight `w_{r,s}` simultaneously by minibatch SGD on logistic loss,
using the same learning rate `eta`, batch size `B`, and `T=N/B` iterations.
The data, Gaussian initializations, and minibatch construction are the native
random inputs; the theorem statement uses `w.h.p.` without separately spelling
out their joint probability space. Appendix B defines generic `w.h.p.` as
`1-1/poly(m,n,p,delta,1/epsilon)`.

## 5. Assumption 4.4: exact logical form

The source states that there exists an integer `T'<T` such that for every
`t>=T'`:

1. there exists an expert `s in [k]` such that for every population input
   `(x,y=+1)~D`, the `o_1` patch is in `J_s(w_s^(t),x)` and its gate is at
   least every other selected-patch gate; and
2. there exists an expert `s in [k]` satisfying the analogous condition for
   every `(x,y=-1)~D` and `o_2`.

The exact order is

`exists T' < T, for all t >= T', exists s_+(t), exists s_-(t), for all population inputs`.

Consequences of that order:

- the two class witnesses need not be distinct;
- neither witness is required to remain the same expert over time;
- the assumption is deterministic once a training trajectory is fixed;
- it contains no explicit probability qualifier;
- it requires inclusion and a weak maximum, not a strict margin;
- it covers all population inputs, not merely the training sample;
- it does not quantify how far before `T` entry occurs; and
- its phrase `for all t>=T'` is naturally read within the finite training
  horizon, although the statement omits an explicit `t<=T` restriction.

The paragraph immediately after Assumption 4.4 says it is required because
tracking joint router dynamics is difficult, reports empirical verification,
and leaves its theoretical proof for future work.

## 6. Theorem 4.5

Conditional on Assumption 4.4, for every `epsilon>0`, the theorem gives the
sufficient scales

- `m = Omega(k^3 n^2 l^6 p^12 delta^6 / epsilon^16)`,
- `N = Omega(k^4 l^6 p^12 delta^6 / epsilon^16)`,
- `B = Omega(k^2 l^4 p^6 delta^3 / epsilon^8)`,
- `eta = O(1/(m poly(l,p,delta,1/epsilon,log m)))`, and
- `T = O(k^2 l^2 p^6 delta^3 / epsilon^8)`,

and concludes, with high probability,

`P_{(x,y)~D}[y f_M(theta^(T),x)>0] >= 1-epsilon`.

The appendix full version, Theorem F.5, uses soft-order notation and the same
logical dependency.

## 7. Where Assumption 4.4 is used

Theorem F.5's proof first restricts to `t>=T'`. For the class witness it sets
`p_{1,s_1}^{(t)}=1` and uses normalized-gate maximality to infer
`G_{j_{o_1},s_1}^{(t)}>=1/l`, hence `v_{1,s_1}^{(t)}>=v_1^{(t)}/l`; it does the
same for class `-1`. The proof then invokes Lemma H.4 and says the remaining
argument follows Theorem F.3.

Appendix H supplies nontrivial conditional machinery: activation-pattern
coupling (H.1), pseudo-gradient magnitude (H.2--H.3), and minibatch loss
descent (H.4). These are source-backed only under their own width, step-size,
independence, and time-window conditions; Assumption 4.4 is not literally the
only mathematical ingredient in Theorem 4.5.

## 8. Decisive source quantifier defect

The proof needs enough iterations **after** `T'` to accumulate the loss
decrease supplied by Lemma H.4. Assumption 4.4 says only `T'<T`. It permits,
for example, `T'=T-1`. Neither the theorem nor the proof states a lower bound
on `T-T'`, yet the convergence count is of the same polynomial order as the
entire stated `T`. Therefore Theorem 4.5 does not follow verbatim from
Assumption 4.4 as written. A timely-entry condition or a changed training
horizon would be a theorem repair, and PMOE-C0 is not authorized to make it.

## 9. Reconstruction verdict

The paper genuinely leaves joint proper-routing dynamics open. It does **not**
support the stronger claim that proving Assumption 4.4 alone, with its printed
quantifiers, automatically yields a fully valid end-to-end theorem. The source
also leaves a gate-formula inconsistency and tie behavior unresolved.

