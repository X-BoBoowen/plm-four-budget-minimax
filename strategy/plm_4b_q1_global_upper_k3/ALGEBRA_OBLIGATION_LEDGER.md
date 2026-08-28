# Frozen Algebra Obligation Ledger

Status: `OPEN OBLIGATIONS — NO CONCLUSION RECORDED`

## A. Safe selector

- [ ] If `x<=y`, prove `T_mu<=2 T_pi`, including zeros and equality.
- [ ] If `y<x`, prove `T_pi<=2 T_mu`, including limiting boundaries.
- [ ] Conclude only the selected safe envelope is at most `2W`.

## B. Unsafe fallback

Let `delta=eta/C_rad` and `h=sqrt(log(en)/n)`.

- [ ] If `h>delta`, derive a constant lower bound on `q` using an explicit elementary logarithm inequality.
- [ ] On O-unsafe with `h<=delta`, use `bar_s>eta` and `x<=y` to obtain a constant lower bound on `X` by an exhaustive split.
- [ ] Prove the mirror statement on R-unsafe.
- [ ] Do not infer a theorem from a search non-hit or solver failure.

## C. Intermediate envelope

Define

```text
A=(a+s^2), D=xy, V=min(A,D,T_mu,T_pi).
```

- [ ] Prove `V<=W<=4V` without division.
- [ ] Prove `X/5<=V<=6X` by explicit exhaustive cases.
- [ ] Conclude `W<=24X`; constants need not be optimized.

## D. Expected-risk assembly

- [ ] Import the O certificate only on O-safe.
- [ ] Import the R certificate only on R-safe.
- [ ] Use clipping/nonnegative loss correctly.
- [ ] Obtain one constant depending only on the frozen regularity tuple.

## E. Quantifiers and measurability

- [ ] Prove the global estimator is Borel for every fixed public `Gamma`.
- [ ] Exhibit the estimator before choosing `P`.
- [ ] Use `inf<=risk(fixed estimator)` for each `Gamma`.
- [ ] Take the outer supremum only after the per-`Gamma` inequality.
- [ ] Do not exchange `sup_Gamma` and `inf_delta_Gamma`.

Any unchecked obligation at termination prevents certification.

