# U05/U06 and U15--U17 Derivation

| Obligation | Exact K0 discharge | Sigma-field/random-index check | Rate consequence | Verdict |
|---|---|---|---|---|
| U05 | I01, I04, R01--R03, R12, R14 and R15 each instantiate the localized multiplier lemma with its displayed fixed or conditionally centered multiplier. | D2 uniform before fits; D1 weighted terms use `FX` or `FT`. | `delta_z||f||+delta_z^2` and weighted `sqrt(z/n)` tails. | **PROVED FOR EVERY ACTUAL R TERM** |
| U06 | I03, I06, R04, R13 and R16 instantiate the quadratic lemma or a fixed-function Bernstein bound. | Fitted D2 functions are frozen before D1; `e_pi^2` is decomposed into represented square, fixed cross and fixed square. | norm comparison and denominator fluctuation; no new term. | **PROVED FOR EVERY ACTUAL R TERM** |
| U15 | `H_pi(m0)<=K delta_z^2`; at `z=n bar t^2`, this is `K bar t^2`. | Uniform over `H`; no fitted index. | comparator objective. | **PROVED** |
| U16 | Objective comparison gives (10)--(11) in `PRIMARY_PROOF.md`; identity (12) gives uniform calibration (13). | `hat m` is measurable in D2 and D1 covariates; no D1 treatment/outcome is frozen. | `||f||2^2+bar t^2+lambda d_all^2+z/n+tau`, with explicit variable tail. | **PROVED** |
| U17 | Evaluate uniform (13) at represented `hat pi-g_pi`. | `hat pi` is D2-measurable; substitution occurs after the uniform supremum. | fitted propensity calibration, no selection amplification. | **PROVED** |

The variable confidence proof retains
`delta_z/sqrt(lambda_R)`.  Its layer-cake contribution is bounded in
`PRIMARY_PROOF.md` by existing `q`, `bx` or `y^2`; hence K0 does not add a
new deterministic upper-envelope term.

