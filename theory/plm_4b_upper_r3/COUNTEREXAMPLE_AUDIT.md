# R3 Boundary and Counterexample Audit

## Registered boundaries

1. `n=1`: `h_n=1>eta`, so the public fallback is used and `q=1` absorbs the
   clipped loss.
2. All sixteen zero/positive budget faces: the same algebraic selector and
   fallback proof applies; positive `rho_n` prevents `0/0` tuning.
3. `x=y`: O is selected exactly as frozen.
4. `bar_s=eta` or `bar_t=eta`: the corresponding branch is safe; DAG
   inequalities are non-strict.
5. Tuning degeneration: impossible because `bar_r>0`, `d>0`, and C14 gives
   a nonempty interval.
6. Denominator near zero: O has an oracle comparator with `D_n>=v_/2`; R
   uses its frozen floor and the good-event denominator is at least `v_/2`.
7. Unattained function-class infimum: M1 first-within-`tau_n` selection is
   defined without attainment.
8. R1 singleton: `x<=y` and, for large `n`, the safe rule routes to O; D is
   absent. For remaining `n`, fallback is rate-absorbed.

## Adversarial algebra

The rate absorptions were checked separately on `h<=y`/`y<h` for O and
`h<=x`/`x<h` for R. No term with linear `h_n` remains outside `q+T_mu` or
`q+T_pi`.

## Negative finding

No selector, tuning or calibration counterexample was certified. This
non-hit is not used as proof. The decisive negative result is logical: an
arbitrary set-valued class does not supply the descriptive-set-theoretic
hypotheses needed by M1 or M3, so unrestricted measurable selection is not
proved.

