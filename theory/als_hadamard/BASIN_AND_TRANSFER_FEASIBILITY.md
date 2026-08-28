# Basin and transfer feasibility boundary

## Certified in K1

- exact nonsingular positive-loss fixed construction;
- smooth local blockwise fixed manifold;
- exhaustive tangent space;
- complete one-sweep spectrum;
- exact zero transverse multipliers;
- explicit neighborhood on which all unique solves exist.

## Not certified in K1

- a forward-invariant tubular neighborhood;
- an explicit nonlinear quotient contraction radius/rate;
- a full local basin theorem;
- probability that random initialization enters any such basin;
- persistence under normalized-Gaussian factor perturbations;
- persistence when the target tensor is random rather than orthogonal;
- any superlinear-width lower bound for the K0 source model.

## Why random transfer is a separate theorem

The construction uses exact coordinate blocks, exact Walsh closure, and exact
zeros on half the coordinates. A random orthogonal change already destroys the
literal row support while preserving only abstract orthogonality; independent
Gaussian true factors further change all three core Grams and remove the exact
coordinate decomposition of `DF_*`. Transferring normal attraction would
require a quantitative perturbation theorem for the fixed manifold and its
basin, plus a probability estimate for initialization. Neither follows from
continuity without dimension-dependent radii and conditioning bounds.

K1 therefore supplies no random-Gaussian obstruction and does not reopen K0.

## Frozen post-capture initialization probability

The first unavoidable obligation is a quantitative lower bound on the mass of
a scale-invariant tubular neighborhood of `M` under the *induced post-capture*
factor law. The tube's codimension is `ell b^2(3r-2b)`, and K1 has neither an
explicit invariant radius nor a distributional small-ball estimate in the
normal coordinates. A bare appeal to continuity or to the zero normal
multipliers cannot yield `r^{-O(1)}` probability. On present evidence this is
not a credible immediate corollary; it would require a separate global
capture/volume mechanism and may be false.

## Near-orthogonal true-core persistence

For `H_A,H_B,H_C=I+E` with `||E||=O(1/r)`, a recognizable single technical
route exists in principle: put the factors on a balanced local chart, prove
dimension-uniform `C^1` closeness of the perturbed sequential map, and apply a
normally-hyperbolic invariant-manifold persistence theorem. The first
unavoidable obligations are (i) control of the noncompact CP scaling gauge,
(ii) persistence of a fixed *positive-residual* manifold rather than merely a
nearby invariant set, and (iii) a bound whose constants survive the growing
dimensions `b,ell,k`. None is supplied here. The route is plausible enough to
name, but not strong enough to authorize transfer credit or K2 automatically.

## Feasibility verdict

- `r^{-O(1)}` post-capture probability: no present single-bridge certificate;
  likely needs a separate global mechanism.
- `I+O(1/r)` persistence: a normal-hyperbolicity route is conceptually
  identifiable, but its dimension-uniform and gauge-controlled hypotheses are
  unproved.
- Neither audit changes the K1 terminal state or the closed K0 disposition.
