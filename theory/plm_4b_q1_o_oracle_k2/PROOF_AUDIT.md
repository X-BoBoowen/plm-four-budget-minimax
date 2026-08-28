# K2 Proof Audit

Status: `ALL FROZEN FATAL GATES PASS`.

## Fatal-gate audit

1. **Normalization/Borel:** the effective domain is exactly the normalization
   hyperplane.  The pivot chart is Borel and dense; the first-within-tolerance
   selector is Borel and exactly normalized.  The all-zero case has a Borel
   fallback and exponential mass.
2. **Frozen definitions:** the R3 estimator, constants, denominator floor,
   tolerance, branch tie, fallback, and clipping are unchanged.
3. **Comparator/denominator:** `D_O`, `hat D_O`, and `tilde D_O` are distinct
   throughout.  Active-floor control uses nonexpansiveness.
4. **Conditioning:** `hat a` uses no D1 outcome.  D1 outcome noise is handled
   conditional on `(D2,X_1:n,T_1:n)`; treatment-residual terms are handled
   before fitted substitution or conditional on covariates as appropriate.
5. **All-z:** all required linear, quadratic, cubic, singular-radius,
   tolerance, denominator, hyperplane, fallback, and clipping terms appear in
   the theorem and numerator ledger.
6. **Integration:** each confidence monomial is integrated; the three
   dangerous ratios have explicit analytic inequalities.
7. **Falsifier/source interface:** the sole falsifier found an old rational-
   enumeration shorthand defect but no defect in the frozen pivot M1
   estimator.  TAME is not used as a proof substitute.

## Boundary audit

| Regime | Audit result |
|---|---|
| `h_n<=y` | `a r<=C(x^2+ay)` |
| `y<h_n` | `a<=x<=y<h_n`, so `a r<=C h_n^2<=Cq` |
| `s=0` | `r=C_rad h_n>0`; all divisions remain legal |
| `a=0` | `ad` and `ad/r` vanish |
| `x<<y` | no deterministic `y^2`; only `ay` remains |
| `x up to y` | inequalities are non-strict and continuous at the tie |
| `r` s-dominated | `r<=Cs`, so `ar,r^2` go to `x^2` |
| `r` h-dominated | `r<=Ch_n`; use the two `y` regimes and `h_n^2<=Cq` |
| cap active | use `d<=B_pi` for (5) and `d<=K_d(y+r+rho)` for (3)-(4) |
| cap inactive | direct structural bound for `d` applies |
| `x=y` | frozen rule selects O; all inequalities allow equality |
| `r=eta` | safe boundary is eligible; frozen non-strict constant inequalities hold |
| `n=1` | `r>=C_rad>eta`, so the O-safe class is empty; the public estimator takes fallback and no O quantifier is lost |

## Independent recalculations

- Effective-domain residual: `sup_gamma |gamma(P_1Ta-1)|` is finite iff its
  coefficient is zero.
- Pivot normalization: substituting the solved coordinate makes the raw sum
  exactly `n`.
- Danger terms: `ad`, `ad/(r sqrt n)`, and `d/(nr)` reproduce equations
  (3)-(5) of the rate proof with no bounded-but-nonvanishing remainder.

Surviving correctness flaws: `0`.

