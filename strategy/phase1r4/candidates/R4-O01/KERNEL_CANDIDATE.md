# R4-O01 Kernel Candidate — Persistent Second-Moment Precision

**Status:** `FROZEN CANDIDATE SPECIFICATION — NOT EXECUTED`  
**Phase authority:** Phase 1R4A Stage 0--1 only.  This file is neither a main
theorem proposal nor authorization to derive, enumerate or experiment.

## A. Frozen object

### Precise mathematical object

Let

`F(w) = m^-1 sum_{i=1}^m f_i(w)`,
`f_i(w)=1/2 (a_i^T w-y_i)^2`,

where `w in R^d`, `d<=2`, `m<=4`, and all entries of `a_i,y_i,w_0` are
rational with absolute value at most four.  The update receives the cyclic
sample index `i_t=1+(t mod m)` and uses standard AdamW state

```text
g_t       = grad f_{i_t}(w_t)
m_t       = beta_1 m_{t-1} + (1-beta_1) g_t
v_t       = beta_2 vbar_{t-1} + (1-beta_2) (g_t odot g_t)
vbar_t    = Q_M(v_t)
mhat_t    = m_t/(1-beta_1^(t+1))
vhat_t    = vbar_t/(1-beta_2^(t+1))
w_{t+1}   = (1-eta_t lambda) w_t
              - eta_t mhat_t/(sqrt(vhat_t)+epsilon)
```

coordinatewise.  `m_{-1}=vbar_{-1}=0`; `beta_1,beta_2,lambda,epsilon` and
the rational schedule `eta_t=eta/(t+t_0)` are fixed independently of the
horizon.  They must satisfy the usual sign/range restrictions and are part of
the explicit finite instance.

For nonzero `x`, `Q_M` preserves the sign and binary exponent
`e=floor(log_2 |x|)` and rounds the normalized significand to nearest with
`M` fraction bits (ties to even).  `Q_M(0)=0`.  The exponent range is
unbounded: underflow, overflow and exponent clipping are excluded.  Only
`vbar_t` is stored in this format.  Weights, sample gradients, the first moment
and arithmetic used after dequantization are exact.  The full-precision control
uses the identical recursion with `Q_M` replaced by the identity.

The terminal target is

`S_T = (T^-1 sum_{t=0}^{T-1} ||grad F(w_t)||_2^2)^(1/2)`.

### Assumptions and quantifiers

The separating statement to be tested is the existence of one explicit member
of the above constant-size class and constants `alpha,c,C>0`, all independent
of `T`, such that the full-precision process obeys
`S_T^FP <= C T^-alpha` for all sufficiently large `T`, while every integer
precision schedule `M(T)=o(log_2 T)` obeys
`limsup_{T->infinity} S_T^{M(T)} >= c`.

This existential family-level quantifier is frozen.  A horizon-dependent
dataset, increasing dimension, changed batching rule or precision-dependent
optimizer parameter is outside the object.

### Input/access and target

- **Input/access:** explicit finite data, exact cyclic order, exact
  hyperparameters, exact update code and the declared `M`-bit state format.
- **Target:** compare the observable `S_T` of the rounded-state and
  full-precision recursions.
- **Excluded information:** test labels, a convergence oracle, unknown optimum
  supplied to the update, stochastic encoding channel, master-weight
  quantization, first-moment quantization, stochastic rounding, underflow and
  overflow.

### Finite instance family

Every instance has at most two coordinates and four examples.  The future
route may choose one explicit rational member of this frozen class.  It may
not enlarge the class or replace cyclic least squares by an arbitrary gradient
sequence.

### Non-reopening map

- Not R2-G03: no exposure score, quality label or affine commutator is used.
- Not G07: no offline-RL compatibility, coverage or Bellman object appears.
- Not R3-S01/S02/S04/S05: no retrieval, weak supervision, performativity or
  self-play seam is revived.
- It is narrower than generic “why Adam works”: the sole variable is the
  precision of one implementation-native persistent buffer.

## B. One separating question

**Is logarithmic mantissa growth necessary, on one fixed constant-dimensional
cyclic least-squares instance, for second-moment-quantized AdamW to retain the
vanishing full-precision order of the terminal stationarity statistic `S_T`?**

Only this question may be answered by the kernel.  A result about one-step
update distance, weight rounding, all-component quantization or a different
optimizer does not answer it.

## C. Primary kernel route

**Route:** `smallest-dimension constructive family` using exact symbolic
derivation.

Starting from `d=2,m=2`, the future authorized kernel would seek one rational
cyclic least-squares instance for which the rounded second-moment state follows
a finite periodic sequence of binary rounding cells.  The checkable output
certificate must contain all of:

1. explicit rational data, initialization and optimizer parameters;
2. exact inequalities fixing every claimed rounding cell (including tie
   exclusions);
3. an exact recurrence or invariant for the resulting cyclic state;
4. a full-precision comparison certificate for `S_T^FP` on the same instance;
5. an iteration-level lower certificate for `S_T^M`, not an accumulated bound
   on parameter discrepancy alone; and
6. the constants and quantifiers needed to imply or refute the frozen
   `M(T)=o(log T)` statement.

No grid search or floating-point trajectory is an exact certificate.  This
route does not authorize an enumerator in Phase 1R4A.

## D. One adversarial falsifier

Attempt to exhibit a uniform state-rescaling/conjugacy or `epsilon`-dominated
stability argument showing that, throughout the frozen constant-size
least-squares class, second-moment rounding produces only a vanishing
perturbation under `eta_t=eta/(t+t_0)`.  Such an argument is independent of
constructing a bad rounding-cell itinerary and would defeat the claimed
necessity even though one-step update discrepancies can be large.

The falsifier succeeds as well if the only obstruction is exactly Gupta et
al.'s one-step denominator event and it cannot be converted to nonvanishing
`S_T` without changing access or the instance with `T`.

## E. Pre-registered result states

- **`SIGNAL`:** all six certificate components in Route C are exact and show a
  nonstandard iteration-level precision boundary, or an exact falsifier proves
  a comparably decision-changing fixed-precision stability result over the
  frozen family.  Consequence: stop; request a post-signal S1 theorem-lineage
  audit and a separate PI decision.  It grants no novelty, paper floor, G7/G8/
  G9 clearance or Idea Generation eligibility.
- **`FAIL`:** the frozen necessity claim is contradicted; the purported
  construction violates a rounding/access/quantifier constraint; it reduces
  to a standard one-step distortion, bit-oracle lower bound or master-weight
  stall; or a direct theorem equivalence is found.  Consequence: close R4-O01
  under its original ID and create no replacement.
- **`INCONCLUSIVE`:** the future authorized resource cap yields neither the
  complete construction certificate nor the independent falsifier.
  Consequence: park this exact object; do not broaden the family, add a second
  route or infer truth from search failure.

## F. Stop conditions

Stop immediately on any of:

1. theorem drift from the one question or frozen quantizer;
2. need for a second primary route;
3. change from cyclic finite data to a prescribed gradient oracle;
4. quantizing weights, first moments or additional components;
5. adding underflow/overflow, a precision oracle or a hidden optimum;
6. calling numerical simulation, a grid or an unproved finite reduction exact;
7. direct same-field collision;
8. inability to establish both the full-precision and rounded-state terminal
   certificates on the identical instance; or
9. recognition that the strongest possible output is only a local update
   discrepancy or otherwise below the theoretical-ML meaning threshold.

