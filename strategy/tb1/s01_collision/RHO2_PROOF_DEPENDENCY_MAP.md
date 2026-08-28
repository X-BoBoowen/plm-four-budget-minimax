# TB1-S01-C0 `rho<2` Proof-Dependency Map

**Scope:** every substantive exponent use in Assumption 2, Theorem 4.1, the
main stopping-time argument, and the appendix proof of Theorem 4.1.  Repeated
restatements of the same parameter choice are grouped but located separately.

## 1. Dependency chain

```text
global Hessian growth
  -> local smoothness at a finite gradient cap G
  -> reverse generalized-PL inequality (Lemma 5.1)
  -> sublevel-to-gradient inversion zeta^{-1}
  -> finite threshold F=zeta(G) and stopping time tau
  -> local Adam descent + momentum-error control before tau
  -> Lemma E.5: upper bound I1 <= escape threshold I2
  -> contradiction tau=T+1
  -> high-probability trajectory cap and stationarity average.
```

The first exponent-critical arrow is the inversion of `zeta`, not the local
descent or martingale concentration.

## 2. Substantive uses

| ID | Source location | Formula/use | Status at `rho=2` | Logical role |
|---|---|---|---|---|
| U1 | Assumption 2 | `0<=rho<2` attached to `||H||<=L_0+L_rho||g||^rho` | The formula itself is defined at 2, but the assumption's allowed set excludes it | Syntactic theorem boundary |
| U2 | Lemma 5.1 discussion, Sec. 5.1 | `zeta(u)=u^2/[3(3L_0+4L_rho u^rho)]` is increasing with range `[0,infinity)` for `rho<2` | For `L_2>0`, its range is bounded above by `1/(12L_2)`; if `L_0=0` it is constant away from zero | Converts every finite sublevel gap into a finite gradient cap |
| U3 | Stopping-time definition (3) | `F=zeta(G)` and `f-f_*<=F => ||g||<=G` by `zeta^{-1}` | Only meaningful below the critical range ceiling; no uniform inverse for arbitrary gaps | Makes all pre-`tau` local estimates legal |
| U4 | Theorem 4.1, lines defining `G` | `G >= (C_1 Delta_1 L_rho)^(1/(2-rho))` | Literal exponent is `1/0`, so the parameter predicate is undefined | Solves the power absorption needed for a large enough escape threshold |
| U5 | Lemma E.5 parameter restatement | The same `G` lower bound is restated before comparing `I_1/I_2` | Same undefined predicate | Appendix implementation of U4 |
| U6 | Lemma E.5 Fact (a) | `G^2 >= 6 Delta_1(3L_0+4L_rho G^rho)` | At 2 this requires `(1-24 Delta_1 L_2)G^2 >= 18 Delta_1 L_0`; it can fail for every finite `G` when `24 Delta_1 L_2>=1` | Gives `W=3L/(lambda G^2) <= 1/(2 Delta_1 lambda)` and hence `I_1<=I_2` |
| U7 | Proof of Theorem 4.1 | `I_1<=I_2`, while `tau<=T` implies strict `I_1>I_2` | Fails whenever U6 cannot be certified; concentration does not fix it | Rules out escape and sets `tau=T+1` |
| U8 | Theorem 4.2 and VRAdam Theorem 6.2 | The same `1/(2-rho)` cap appears in adjacent source results | Undefined at 2 for the same reason | Confirms the boundary is structural to the shared source mechanism, not unique to one martingale lemma |

## 3. First exact failure

Lemma 5.1 itself remains a valid pointwise inequality at `rho=2`:

```text
||g||^2 <= 3(3L_0+4L_2||g||^2)(f-f_*).
```

What fails first is the next inference that `zeta` has unbounded range.  For
`L_0>0,L_2>0`,

```text
zeta(u) = u^2/(9L_0+12L_2u^2),
sup_{u>=0} zeta(u) = 1/(12L_2).
```

Thus a generic initial or stopped suboptimality gap is not converted into a
finite gradient cap.  The appendix uses a stricter constant-budget version:

```text
G^2 >= 6 Delta_1(3L_0+4L_2G^2).
```

No increase of `G` can satisfy this when `24 Delta_1 L_2>=1`.  This is the
precise power-absorption obstruction represented in Theorem 4.1 by
`(C_1 Delta_1 L_rho)^(1/(2-rho))`.

## 4. Checks requested by the PI

- **`2-rho` denominator:** present explicitly in the theorem and Lemma E.5.
- **Sublinear power absorption:** decisive; `G^rho` is absorbed by `G^2`
  only for `rho<2`.
- **Young-inequality slack:** used in the Adam descent/momentum bookkeeping,
  but its exponents are not where the critical failure occurs.
- **Stopping-radius self-consistency:** conditional on a finite `G`, the
  local radius
  `r=min{[5L_rho G^(rho-1)]^-1,...}` and effective smoothness
  `L=3L_0+4L_rho G^rho` remain finite at `rho=2` (outside degenerate constant
  conventions).  The failure is obtaining the cap, not using it locally.
- **Noise/concentration:** Lemmas E.4, E.7--E.9 and the martingale event are
  downstream of the stopped cap and do not use a compensating `2-rho` slack.
- **Parameter degeneration:** decisive.  `G` becomes undefined under the
  literal theorem statement, and every later parameter depends on it.

## 5. Technique failure versus theorem impossibility

The dependency map proves neither convergence nor divergence at `rho=2`.
It shows two narrower facts:

1. the published proof cannot be closed uniformly at the critical exponent by
   substituting `rho=2`; and
2. the frozen Theorem-4.1 hyperparameter predicate is not a real-valued
   predicate after that substitution.

A small-gap theorem could make the displayed critical inequality feasible,
and a genuinely Adam-specific self-normalization lemma might avoid a global
sublevel-to-gradient inverse.  Either changes the theorem statement or adds a
new bridge and must be separately generated and frozen.  Neither can repair
the present frozen Object inside C0.

