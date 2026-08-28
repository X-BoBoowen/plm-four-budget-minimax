# K11 proof audit

## Fatal checks

- Same scalar minimax target across K3-R1 and K5–K10: **pass**.
- Q1 order preserved; estimator fixed before law: **pass**.
- Same M1 public-information interface: **pass**.
- Same \(2n\), expected-\(L_1\), all-\(n\), all-budget scope: **pass**.
- No hidden strict-interior margin beyond \(v_-<B_0^2\): **pass**.
- All lower constants depend only on fixed \(rho\): **pass**.
- Lower components combined by maximum, never by adding incompatible Bayes risks: **pass**.
- K8 direction and factors 5, 2, 10: **pass**.
- Empty experiment not assigned an artificial rate: **pass**.
- Saturation identification and nonempty-pair quantifiers: **pass**.
- Source statement excluded from proof dependency: **pass**.

## Adversarial checks

The most plausible assembly error is to assume one public pair must realize all lower terms. It need not: for each component, the corresponding witness lower-bounds the outer supremum, so the single risk number exceeds every component. Taking their maximum is valid. The proof never claims a sum of five testing risks.

The most plausible boundary error is to extrapolate the interior formula to saturation. The explicit slack \(m_\rho\) vanishes at saturation, while K5 identifies \(\pi=0\); the theorem therefore states separate strata.

Verdict: **no mathematical or quantifier incompatibility found in the frozen assembly**.

