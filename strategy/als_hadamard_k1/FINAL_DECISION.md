# ALS-HADAMARD-K1 final decision

## Closure inherited only as governance

The PI closure

> `ACCEPT KERNEL INCONCLUSIVE AND CLOSE ALS-CORE-K0 — PARK WITHOUT CREDIT`

is recorded. ALS-CORE-K0 remains closed with zero scientific credit. The K1
result below is an independent orthogonal-core kernel and neither repairs nor
reopens K0.

## Gate A

`PASS — EXACT`.

- Each Walsh block reconstructs its diagonal tensor by two character-
  completeness sums.
- The full construction reconstructs exactly the first `s=r/2` diagonal atoms
  and has relative Frobenius loss `1/sqrt(2)`.
- The complete ordered pair-design Grams are
  `I_k,b^-1 I_k,b^-1 I_k`, including cross-block columns.
- All three unique `P->Q->R` normal-equation updates return the frozen factors.
- `k/(r log_2 r)->L/2` and `k/r^2=1/(4ell)->0`.

Exact asymptotic qualification: on an infinite `b=4^m` sequence, admissible
fixed `L` are powers of two, so exact limit coefficients are dyadic. Any
predeclared positive `r log r` scale is reached within a factor below two; not
every real coefficient is attained exactly.

## Gate B and post-signal collision audit

`NO DIRECT THEOREM-LEVEL COLLISION LOCATED — NO NOVELTY CREDIT`.

The closest reusable mechanism is semidefinite-Hessian quotient analysis for
alternating low-rank optimization. The closest positive-loss landscape result
uses tensor-ring rather than CP parametrization. Current CP-AltLS and smooth-
variety convergence results do not contain the frozen positive-loss
block-Walsh fixed manifold or its complete normal spectrum. The mandatory
post-signal pass did not change this bounded finding. Search non-hit supplies
no priority, novelty, truth, or paper credit.

## Gate C exact structural result

Let `M` be the product over support blocks of the graph obtained by freely
varying nearby `(Q_u,R_u)` with invertible `Q_u odot R_u` and setting

`P_u=D_(1)(Q_u odot R_u)[(Q_u odot R_u)^T(Q_u odot R_u)]^(-1)`.

After restricting to the neighborhood where the other two pair designs are
also invertible, every point of `M` exactly represents the supported half and
is a positive-loss sequential-ALS fixed point. Its dimension is
`2 ell b^3`.

The differential of the CP representation has

`ker DF_*=T_*M`,

`rank DF_*=ell b^2(3r-2b)`.

The missing-half residual is orthogonal to every second derivative of the CP
map, so the Hessian is exactly `(DF_*)^*DF_*`. The complete one-sweep
Jacobian is an oblique idempotent projection onto `T_*M`:

- eigenvalue `1`, algebraic/geometric multiplicity `2 ell b^3`;
- eigenvalue `0`, algebraic/geometric multiplicity
  `ell b^2(3r-2b)`;
- no other eigenvalue, extra center, or Jordan block.

Every transverse multiplier is zero. Every unit multiplier is integrated by
the explicit fixed graph. This certifies the frozen local normal-spectrum
classification rather than mere fixed-point existence.

## Domain and nonlinear boundary

The complete sweep is real analytic on the explicit open sequential domain
`U_seq` where its three successive pair designs have singular values bounded
below by `1/2,1/(2sqrt(b)),1/(2sqrt(b))`. The stated radius
`rho_0=1/[16sqrt(bk)]` certifies the corresponding three *input* pair designs;
it is not presented as a forward-invariant full-sweep ball.

K1 does not prove an explicit invariant tube, nonlinear quotient contraction,
dimension-dependent basin radius, controlled tangential drift, or random-
initialization mass. Short floating trajectories are diagnostics only.
Therefore terminal 8 is not available.

## Probability and transfer boundary

An `r^{-O(1)}` post-capture initialization probability needs a separate tube-
volume/global-capture theorem and has no current single-bridge certificate.
Near-orthogonal `I+O(1/r)` persistence has a plausible normal-hyperbolicity
route, but still needs gauge control, dimension-uniform `C^1` bounds, and
positive-residual fixed-manifold persistence. Neither is proved or authorized.

## Single terminal decision

`CERTIFIED NORMALLY ATTRACTING ORTHOGONAL-CORE FIXED MANIFOLD — PROVISIONAL STRUCTURAL SIGNAL ONLY`

## Exact scientific meaning

The frozen deterministic orthogonal core admits a nonsingular,
`k=Theta(r log r)`, constant-positive-loss sequential vanilla-ALS fixed
manifold whose entire linear normal spectrum is zero. This is not a certified
nonlinear basin, same-random-model lower bound, K0 phase transition, Idea,
Program, theorem program, or ICLR paper result. It authorizes no successor
kernel automatically.
