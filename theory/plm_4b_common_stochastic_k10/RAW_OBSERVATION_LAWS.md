# Raw Observation Laws

For `u in {-L,0,L}`, write the treatment mass as

`p_u(z gamma)=alpha_u+z xi_u`.

The coefficients are

`alpha_L=alpha_-L=(v+gamma^2)/(2L^2)`,

`xi_L=gamma/(2L)`, `xi_-L=-gamma/(2L)`,

`alpha_0=1-(v+gamma^2)/L^2`, `xi_0=0`.

All three `alpha_u` are positive by the channel certificate.  For each
covariate sign `z` and response sign `r`, the six conditional `(T,R)` masses
are exactly

`P_0,z(u,r)=1/2(alpha_u+z xi_u)(1+r z eta/A)`,

`P_1,z(u,r)=1/2(alpha_u+z xi_u)(1+r Delta u/A)`.

These are masses relative to counting measure on the six atoms, conditional
on `X`.  Each label/sign law normalizes because its treatment masses sum to
one and each conditional response sign law sums to one.

The formulas expose every source of label dependence.  The treatment factor
is identical across labels; label 0 tilts the outcome by `z eta`, while label
1 tilts it by `Delta u`.  There is no hidden transition, latent side
information, or label-specific support.

The independent raw-law program reconstructs these atoms directly and rejects
a corrupted `Delta`, label-dependent public classes, and broken coordinate
pairing.  Its success is an audit aid; the identities above are the analytic
objects used later.
