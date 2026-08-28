# Small-Sample and Boundary Closure

Let `q=n^-1/2`.  K6's independently certified native-Q1/M1 parametric lower
states, for the same fixed strict-interior tuple and all budget points,

`R_n,rho^pair(a,s,b,t)>=c_q,rho q`,

where

`d_rho=min{B0/16,B0/(16sqrt(v_-))}` and `c_q,rho=3d_rho/8>0`.

K10 uses this result only on the complementary branches:

1. If `w=0`, the desired right side is zero, so nonnegativity closes the
   claim.
2. If `w>0` and `n<16`, then `w^2<=1<=4q`.  Hence the K6 bound is at least
   `(c_q,rho/4)w^2`.
3. If `n>=16` and `w^2<q`, the K6 bound is strictly larger than
   `c_q,rho w^2`, and therefore also larger than the same quarter-constant.
4. The remaining branch is exactly `n>=16`, `w^2>=q`, `w>0`, already handled
   by the K10 mixture.

These four cases are exhaustive for every `n>=1` and `s,t in [0,1]`.  They
also explicitly cover `s=0`, `t=0`, `s=t`, either strongly imbalanced budget,
and `s=t=1`.

Define

`c_M,rho=min{m/[8192(v_-+m^2/16)], c_q,rho/4}>0`.

Then on every branch

`R_n,rho^pair(a,s,b,t)>=c_M,rho(s wedge t)^2`.

The two valid lower bounds are applied by cases (equivalently, to the same
minimax number by maximum).  Bayes risks under different priors are never
added.
