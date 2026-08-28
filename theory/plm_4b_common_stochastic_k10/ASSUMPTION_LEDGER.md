# Assumption and Fatal-Gate Ledger

| Gate | Analytic disposition | Evidence |
|---|---|---|
| 1. Authority/hash mismatch | PASS | all pre-K10 authorities matched before freeze |
| 2. Post-freeze amendment | PASS | seven protocol files remain at frozen hashes; no amendment |
| 3. Q1 quantifier mismatch | PASS | one public pair precedes adversarial label/index/sign; arbitrary Borel learner retained |
| 4. Public class depends on label | PASS | identical `G_pi,G_mu` under both labels |
| 5. M1/measurability failure | PASS | finite Borel classes and finite pointwise-dense enumerations |
| 6. Either stochastic class over budget | PASS | separate Massart calculations give strict `<s` and `<t` ratios |
| 7. Hidden latent oracle | PASS | dictionary public, realized index/sign/label hidden; no oracle supplied |
| 8. Treatment probability/envelope failure | PASS | strict atom positivity and `L+gamma<B0` |
| 9. Unequal conditional treatment-residual variance | PASS | both labels have exactly `v_-` |
| 10. PLM conditional-mean failure | PASS | `E[epsilon|X,T]=0` atomwise |
| 11. Common-reference failure | PASS | `Delta(v+gamma^2)=gamma eta`; zero atom checked separately |
| 12. G1/G2 mismatch | PASS | both exact routes recover the same two kernels and all Walsh blocks |
| 13. Divergence constant failure | PASS | frozen exponent gives each chi-square `<exp(-511)` |
| 14. Expected-L1 Le Cam failure | PASS | legal two-mixture test gives `>3Delta/8`, hence `>=Delta/8` |
| 15. All-`n` closure failure | PASS | exhaustive four-branch split with K6 native `q` lower |
| 16. Stronger strict-interior assumption | PASS | only `B0>=3`, `0<v_-<B0^2`, `v_+>=v_-` used |
| 17. Theorem drift | PASS | target remains exactly `c_M,rho(s wedge t)^2`; no retuning/replacement |
| 18. Novelty/attribution error | PASS WITH RESTRICTION | squared stochastic phenomenon and fuzzy/Walsh ancestry credited as prior art |

## Assumptions actually used

The hard family uses the fixed tuple only through `B0`, `v_-`, and the
positive slack quantity `m`.  `v_+` is used solely to include exact variance
`v_-` in the allowed interval; `c_rad` is carried as part of the authoritative
tuple but is not strengthened.  The theorem constant is tuple-dependent and
need not remain uniform as `v_-` approaches zero or `B0^2`.

There is no sparsity oracle, latent-coordinate disclosure, computational
assumption, Gaussianity assumption, or asymptotic sample-size qualification.
