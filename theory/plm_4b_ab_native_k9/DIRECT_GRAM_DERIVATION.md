# G2 Direct Raw-Mass Gram Derivation

This calculation starts again from raw masses and does not invoke the G1
kernel formula.

For a fixed label define the raw sign difference at one of the six atoms by

`E_l(tau,r)=P_l^{+}(tau,r)-P_l^{-}(tau,r)`.

Direct subtraction of the two original conditional laws gives

`E_0=xi+r alpha c`,

`E_1=r alpha k-xi(1+r d_tau)`.

The sign average is `Q=(P_l^++P_l^-)/2`.  Therefore, at covariate `x`, the
likelihood deviation of latent pair `(j,sigma)` is obtained directly as

`sigma phi_j(x) E_l(tau,r)/(2Q(tau,r))`.

Define the raw energy

`K_l^raw=sum_{tau,r} E_l(tau,r)^2/[4Q(tau,r)]`.

For two latent pairs `(j,sigma)` and `(j',sigma')`, multiplying the raw
deviations, summing over the six atoms, and then averaging over uniform `X`
gives

`G_l((j,sigma),(j',sigma'))`

`=sigma sigma' E[phi_j phi_j'] K_l^raw`

`=sigma sigma' 1{j=j'} K_l^raw`.

Thus the exact blocks are:

- same coordinate, same sign: `+K_l^raw`;
- same coordinate, opposite sign: `-K_l^raw`;
- different Walsh coordinates: `0`.

Only after completing this raw derivation do we compare it with G1.  Since
`E_l/(2Q)` equals the independently derived likelihood coefficient atom by
atom,

`K_l^raw=sum Q[E_l/(2Q)]^2=K_l`.

The two routes therefore give the same exact kernel.  The equality was also
checked on exact rational fixtures by separately implemented code; the
program receives consistency credit only, not proof credit.
