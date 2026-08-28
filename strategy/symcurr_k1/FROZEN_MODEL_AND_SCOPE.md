# SYMCURR-K1 frozen model and scope

**Frozen:** `2026-08-12T14:59:54.1231063+08:00`.

## Native model

The unchanged K0 network and loss are

\[
f_\theta(x)=\sum_{j=1}^{m}a_j[w_j^\top x+b_j]_+,
\qquad
L_D(\theta)=\frac1{2n}\sum_{i=1}^n(f_\theta(x_i)-y_i)^2.
\]

All `a_j,w_j,b_j` train by exact single-example SGD with one fixed rational
step size and `ReLU'(0)=0`.  Curricula are indefinitely repeated permutations
of the same finite rational multiset.  Paired curricula use identical data,
model, step, and initialization.  Differentiable claims require a common
strict gate itinerary.

## Frozen K1 candidate envelope

- primary model: `d=1,m=2,n=3`;
- inputs: `x=(-1,0,1)`;
- labels: the K0 120 nonconstant triples from `{-2,-1,0,1,2}`;
- step sizes: `eta in {1/8,1/4,1/2,1}`;
- noncyclic representatives: `ABC` and `ACB`;
- periods: one or two epochs;
- candidate recovery uses only K0's existing seeds and search semantics;
- certification requires exact rational, interval/Krawczyk, or algebraic
  isolation evidence;
- natural initialization remains independent uniform coordinates on
  `[-4,4]^{m(d+2)}` fixed before a witness.

## Correction object

Write `q_j=(a_j,h_j)`, `h_j=(w_j,b_j)`, and define

\[
\mathcal C_+=\{q_j=c_jq,\ c_j>0,\ j=1,\ldots,m\}.
\]

The representation redundancy is normalized by `sum_j c_j^2=m`, with the
remaining sign fixed by `c_j>0`.  This normalization is a coordinate choice,
not a learner assumption.

## Explicitly unavailable

No optimizer, loss, activation, curriculum protocol, data grammar, width,
sample-count route, favorable initialization law, neuron labels, new theorem
route, large experiment, abstract, paper, K2, or automatic pivot is authorized.
Finite-time amplification cannot be called asymptotic specialization.

Formal progress at entry is `12% — NO ACTIVE IDEA; AUDITED MATHEMATICAL ASSETS
PRESERVED`; all K0 search non-hits remain zero evidence.
