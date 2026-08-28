# Common-support construction

## Level-1 baseline

A tagged direct sum would use disjoint support blocks and let `X` identify q/P/O/ab/M. It trivially transports the separate lower bounds and is assigned `ZERO-CREDIT BASELINE`. It is not used below.

## Level-2 construction

All components use the same finite group, the same support, and

`P_X*=Unif((Z/2Z)^{m*})`.

The marginal distribution of `X` is exactly identical across q/P/O/ab/M, all coordinates, signs, and labels. There is no component coordinate in `X`, no disjoint support event, and no deterministic function of `X` reveals the component. The partition of frequencies is public, but every band is present in the public description before Nature chooses a subfamily.

Every nonzero Walsh character is Rademacher-valued, mean zero, and unit norm under `P_X*`. Any two allocated frequencies are orthogonal. Increasing the host dimension to accommodate all bands therefore leaves every within-component Gram identity unchanged.

## q embedding

The scalar q experiment is made `X`-independent under the same `P_X*`. To avoid an avoidable treatment-support cue, use the already certified three-point channel at mean zero:

`T in {-L,0,L}`, `E(T|X)=0`, `E(T^2|X)=v0`.

For `theta in {−d_rho*/sqrt(n),+d_rho*/sqrt(n)}`, put `Y=(B0/2)R` with

`Pr(R=r|X,T=t)=1/2[1+2r theta t/B0]`.

Then `mu=pi=0`, `beta=theta`, and all Candidate-C5 q bounds are unchanged because the likelihood energy uses only `E(T^2)=v0`. In particular

`K_q=4(d_rho*)^2v0/(nB0^2)<=1/(64n)`.

Thus q shares both `P_X*` and the nonparametric treatment alphabet. Extra public functions do not enter its law.

## Component subfamilies

On an active branch, P/O/ab/M uses its original raw law with `z=sigma phi_j`, now with `j` restricted to its preallocated band. On an inactive branch, define that component's splice subfamily to be the common q subfamily. This yields five nonempty named subfamilies in the same `P(Gamma*)` for every cell while preserving the original all-n logic.

## No hidden tag

Different conditional laws can of course be statistically distinguishable from observations; a minimax lower bound never forbids that. What is excluded is free public identification. Here the public pair and `P_X*` are the same under every component, and the observed `X` marginal is identical. Any inference about the active band must come from the same sample whose information is bounded by the component testing experiment.

This is Level 2, not Level 3: the frequency multiplexing is finite and explicit but engineered rather than a natural nested model class.
