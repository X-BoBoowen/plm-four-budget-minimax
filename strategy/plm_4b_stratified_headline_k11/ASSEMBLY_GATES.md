# Frozen Assembly Gates

**Freeze time:** `2026-08-23T22:52:09.2811594+08:00`

## Upper-import gates

U1. A fixed-`Gamma` Borel estimator is exhibited.

U2. The selector uses the public pair and known budgets only.

U3. A safe fallback covers invalid/large-radius branches.

U4. Clipping preserves measurability and the declared envelope risk.

U5. The theorem has Q1 order `sup_Gamma inf_delta_Gamma sup_P`.

U6. It holds for every integer `n>=1`.

U7. It holds for all `(a,s,b,t) in [0,1]^4`.

U8. Constants depend only on the one fixed `rho`.

U9. K3-R1 and K5--K10 use the same Q1/M1 statistical model.

U10. No hidden positive distance from saturation is required beyond fixed strict-interior `v_-<B0^2`.

Failure of any U gate is a mathematical assembly failure.

## Lower-assembly gates

L1. K6 q/P, K7 O, K9 ab and K10 M bound the identical scalar `R_{n,rho}^{pair}`.

L2. Different public pairs are allowed only because the scalar has an outer supremum over pairs.

L3. Each imported bound uses expected absolute error, `N=2n`, every `n`, every budget and a constant depending on the same fixed `rho` only.

L4. Let `c_min,rho=min(c_q,rho,c_P,rho,c_O,rho,c_ab,rho,c_M,rho)>0`. Taking a maximum gives `R>=c_min,rho max{q,ab,M,O,P}`.

L5. No priors or Bayes risks are added across components.

L6. `max{q,ab,M,O,P}>=(q+ab+M+O+P)/5`.

L7. K8 algebra is audited in both directions: `S0<=X<=2S0`, where `S0=ab+M+O+P`.

L8. Therefore `q+S0 >= (q+X)/2` and `R>=c_min,rho(q+X)/10`.

L9. Historical source lower `q+AB+M` is not a proof dependency.

Failure of any L gate is a mathematical assembly failure.

## Boundary gates

B1. E follows directly from `|u|<=B0`, and the empty experiment is excluded from the minimax statement rather than assigned a formal rate.

B2. S proves `u=+-B0` with conditional probabilities `1/2`, then `pi=0`, then `beta=E[TY]/B0^2`.

B3. The S upper holds for every nonempty public pair; the S lower uses one legal singleton pair under the same outer supremum.

B4. Both S bounds hold for every `n`, all budgets, expected `L1`, and require no nuisance learnability.

## No-drift gate

Any change to the frozen rate, strata, constants, Q1 order, expected-`L1` loss, known-budget status or nonempty-pair convention triggers Terminal E before mathematical or novelty evaluation.
