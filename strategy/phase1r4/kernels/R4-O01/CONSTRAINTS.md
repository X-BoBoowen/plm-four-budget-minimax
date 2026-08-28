# R4-O01 Execution Constraints

**Freeze time:** `2026-08-09T16:59:57.3253499+08:00`  
**Status:** `FROZEN PI INTERPRETATION — NOT A NEW FORMULATION`

## 1. Instance and update

The frozen class consists of

`F(w)=m^-1 sum_{i=1}^m 1/2(a_i^T w-y_i)^2`,

with `d<=2`, `m<=4`, rational `a_i,y_i,w_0` of absolute value at most four,
the fixed cyclic order `i_t=1+(t mod m)`, and the exact AdamW recursion in the
candidate file.  Full precision and rounded runs use identical data,
initialization, cyclic order, hyperparameters and arithmetic; only persistent
storage of the second moment differs.

## 2. Optimizer parameters

The selected values must be rational, independent of `T` and `M`, and satisfy

`0 <= beta_1 < 1`, `0 < beta_2 < 1`, `epsilon > 0`, `eta > 0`,
`t_0 >= 1`, and `lambda >= 0`.

The step size is `eta_t=eta/(t+t_0)`.  `lambda=0` is allowed.  The selected
parameters must make every decay factor and update defined.  Instability may
not be manufactured with `epsilon=0`, underflow, overflow or exponent clipping.

## 3. Quantizer

For `x!=0`, let `e=floor(log_2 |x|)` and write
`|x|=2^e s`, `s in [1,2)`.  `Q_M` preserves sign and exponent and rounds `s`
to the nearest grid point with `M` fraction bits, resolving an exact midpoint
by ties to even.  `Q_M(0)=0`.  The exponent range is unbounded.  Only the
persistent `vbar_t` is stored in this format; weights, gradients, first moments
and arithmetic after dequantization are exact.

The execution must separately handle ordinary cells, exact ties, exponent
transitions, `M=0`, `x=0` and the absence of underflow/overflow.

## 4. Precision schedule

For every horizon `T`, the complete length-`T` run uses one integer precision
`M=M(T)`.  Precision does not vary with `t` inside a run.  The phrase
`M(T)=o(log_2 T)` means

`M(T)/log_2(T) -> 0`.

This includes constant schedules and integer schedules diverging to infinity
sublogarithmically.  Data, initialization, optimizer parameters and cyclic
order are identical for every `T` and every precision schedule.

## 5. Exact positive claim

A positive signal must prove the existence of one fixed frozen instance and
constants `alpha,c,C>0`, independent of `T` and `M`, such that for every
sufficiently large `T`,

`S_T^FP <= C T^(-alpha)`,

and for every integer-valued schedule `M(T)=o(log_2 T)`,

`limsup_{T->infinity} S_T^{M(T)} >= c`.

A stronger sufficient certificate may instead give constants `c_0,c>0` such
that for all sufficiently large `T` and all integers
`M<=c_0 log_2 T`, `S_T^M>=c`.

The following do not decide the claim: one fixed precision, one specially
chosen schedule, finite horizons, parameter distance, one-step update
distortion, or data/hyperparameters depending on `T` or `M`.

The logical negation relevant to a full falsifier is not the stability of one
instance.  It must eliminate every possible fixed instance that could meet the
full-precision premise.

## 6. Valid falsifier

A `GLOBAL FALSIFIER CERTIFIED` result must establish at least one of:

1. throughout the frozen class, whenever the same-instance full-precision rate
   holds, there exists an integer sublogarithmic `M(T)` with
   `S_T^{M(T)}->0`;
2. more strongly, every fixed or diverging mantissa precision preserves
   stationarity for all such instances;
3. the frozen positive quantifiers are impossible under positive `epsilon`,
   unbounded exponent and the `1/t` schedule; or
4. a direct theorem equivalence already covers the whole frozen claim.

A stability result only for strongly convex/full-rank/interpolating or another
proper subclass is partial unless it also proves that every instance satisfying
the full-precision premise belongs to that stable structure.

## 7. Falsifier obligations

The falsifier must distinguish:

- relative quantizer/state error;
- recurrent second-moment error;
- bias-corrected denominator error;
- one-step update error;
- accumulated trajectory error; and
- the aggregate-gradient stationarity statistic `S_T`.

It must audit full-rank and rank-deficient quadratics, component gradients that
do and do not vanish at the aggregate optimum, `lambda=0` and `lambda>0`,
bias-correction transients, boundedness, the `1/t` summability structure, fixed
`M`, and diverging sublogarithmic `M(T)`.  A bound with a factor such as
`T^p 2^(-M)` does not falsify the claim for sublogarithmic precision and must be
reported as such.

The only permitted falsifier verdicts are:

- `GLOBAL FALSIFIER CERTIFIED`;
- `PARTIAL STABILITY RESULT — DOES NOT DECIDE`;
- `FALSIFIER FAILED`.

## 8. Sole constructive grammar boundary

If the falsifier is not global, the only primary route remains the candidate's
smallest-dimensional exact symbolic construction.  It must audit
`d=1,m=1`, `d=1,m=2`, and `d=2,m=1` before a frozen `d=2,m=2` grammar.  It may
choose one fixed rational instance within the candidate bounds but may not
replace cyclic least squares with an arbitrary gradient sequence.

A construction signal requires all ten Phase 1R4B obligations: fixed instance;
same data/hyperparameters for every horizon; exact rounding-cell itinerary;
ties and exponent transitions; rounded recurrence control; full-precision
`S_T` rate; rounded iteration-level `S_T` lower bound; uniformity over every
sublogarithmic schedule; constants `c,C,alpha,T_0`; and a strict distinction
from a one-step distortion result.

## 9. Boundary cases for final audit

The final audit must explicitly cover `T=1` and large `T`; `M=0`, fixed `M`,
and diverging sublogarithmic `M(T)`; fixed `epsilon->0+`; `beta_1=0`;
`beta_2` near zero and near one; `lambda=0`; rank deficiency; zero aggregate
gradient with nonzero component gradients; exact rounding ties; exponent
transitions; identical full/rounded instances; uniform constants; `limsup`
versus finite subsequences; stationarity versus parameter divergence; and
Tang/Gupta exact-object absorption.
