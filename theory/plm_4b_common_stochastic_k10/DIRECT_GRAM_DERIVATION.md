# G2: Direct Raw-Mass Gram Derivation

This route starts again from raw masses and does not invoke the G1 energy
formula.  For a response/treatment atom let

`P_l,z(u,r)=Q(u,r)+z C_l(u,r)`.

Direct expansion gives

`C_0(u,r)=1/2(xi_u+r alpha_u e)`,

`C_1(u,r)=1/2 xi_u(1+r d_u)`.

Their total masses vanish: `sum C_l=0`.  Define the raw quadratic sums

`J_l=sum_(u,r) C_l(u,r)^2/Q(u,r)`.

Thus

`J_0=sum_(u,r)(xi_u+r alpha_u e)^2/[2(alpha_u+r xi_u e)]`,

while use of `Q=alpha_u(1+r d_u)/2` gives

`J_1=sum_(u,r) xi_u^2(1+r d_u)/(2alpha_u)`

`   =sum_u xi_u^2/alpha_u=gamma^2/(v+gamma^2)`.

This independently recovers exactly the two numerical kernels displayed by
G1: `J_l=K_l`.

Now attach coordinate/sign choice `(j,sigma)`.  The conditional raw law is

`Q+sigma phi_j(X) C_l`.

For two choices `(j,sigma)` and `(k,tau)`, direct summation over the uniform
dyadic `X` gives the one-observation likelihood-product Gram entry

`1+sigma tau E[phi_j phi_k] J_l`.

Walsh orthogonality therefore produces exactly:

- same coordinate, same sign: `1+K_l`;
- same coordinate, opposite sign: `1-K_l`;
- different coordinates: `1`.

All values are exact rational expressions for rational-square fixtures.  The
forward checker independently compared the raw `C_l^2/Q` sums with G1 on all
blocks; a mismatch was frozen as a fatal proof failure and did not occur.
