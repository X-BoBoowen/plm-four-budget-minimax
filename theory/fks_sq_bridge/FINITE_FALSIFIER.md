# Hostile Finite Falsifier

This is an exact, hand-checkable counterexample to the frozen independence/marginal-resampling proof step. It is **not** a counterexample to Theorem 4.1 or 3.3.

## Finite object

- Domain: `X={x0}`.
- Hypotheses: `F={f_+,f_-}` with `f_+(x0)=+1`, `f_-(x0)=-1`.
- Prior: `mu(f_+)=mu(f_-)=1/2`.
- Example distribution: `rho(x0)=1`.
- Random draws: `f,g` independent from `mu`; `x=z=x0`.
- Arithmetic: all probabilities are rational with denominator two or four.

The sign matrix is the two-by-one column `(+1,-1)^T`. No solver, floating point calculation, asymptotic limit, or search non-hit is used.

## Exact joint table

`B=g(x0)f(x0)` is:

| `f` | `g` | probability | `B` | oracle prediction `g(z)B` | target `f(z)` |
|---|---|---:|---:|---:|---:|
| `f_+` | `f_+` | `1/4` | `+1` | `+1` | `+1` |
| `f_+` | `f_-` | `1/4` | `-1` | `+1` | `+1` |
| `f_-` | `f_+` | `1/4` | `-1` | `-1` | `-1` |
| `f_-` | `f_-` | `1/4` | `+1` | `-1` | `-1` |

Thus `B` is marginally uniform, but conditional on `(f,g)` it is deterministic. For example,

`Pr[B=+1 | f=f_+,g=f_+]=1`, while `Pr[B=+1]=1/2`.

Hence `B` is not independent of the pair `(f,g)`. It is only independent of the separately drawn test point `z`.

## Oracle and decoupled residuals

1. **Oracle-aided accuracy residual:** `Pr[P_or(z)=f(z)]-1/2 = 1/2` because `P_or(z)=g(z)g(x0)f(x0)=f(z)` identically.
2. **Marginal-resampling residual:** replace `B` by an independent fair `B_tilde`. Then `P_dec(z)=g(z)B_tilde` is a fair sign independent of `f`, so `Pr[P_dec(z)=f(z)]-1/2=0`.
3. **Signed-correlation gap:** oracle `E[P_or f]=1`; decoupled `E[P_dec f]=0`; strict exact gap `1`.
4. **Dependence residual:** `Pr[B=+1,f=f_+,g=f_+]-Pr[B=+1]Pr[f=f_+,g=f_+]=1/4-1/8=1/8`.

## Assumption-by-assumption audit

- Finite sign matrix/hypothesis class: satisfied.
- Rational prior and example distribution: satisfied.
- Independent draws `f,g~mu` and `x,z~rho`: satisfied.
- Oracle predictor definition preceding the frozen step: satisfied.
- Bernoulli marginal for `B`: satisfied; `B` is fair.
- Frozen claimed independence from `(f,g,z)`: strictly false by residual `1/8`.
- Claimed preservation of positive average weak advantage under marginal resampling: strictly false by correlation gap `1`.

## Independent manual verification

The four-row table is one verification. A second route uses `a(f,g)=f(x0)g(x0)`: `a^2=1` always, so `E a^2=1`, while symmetry gives `E a=0`, so independent marginal resampling has correlation `(E a)^2=0`.

## Scope label

`PROOF-STEP COUNTEREXAMPLE ONLY`.

The object does not negate Lemma A.4 under every possible interpretation: for this tiny class, a separate target-independent feature distribution can contain both constant signs. It shows that the printed oracle-removal justification is invalid and that a different lemma is needed. It therefore cannot support the sentence “Theorem 4.1 is false.”

