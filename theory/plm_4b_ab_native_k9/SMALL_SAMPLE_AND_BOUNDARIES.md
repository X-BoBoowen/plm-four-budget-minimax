# Small-Sample and Boundary Closure

Let

`q=n^(-1/2)`,

`d_rho=min{B0/16,B0/(16sqrt(v0))}`,

`c_q,rho=3d_rho/8`.

The certified K6 native singleton experiment gives, for the same Q1 minimax
number and every public budget cell,

`R_n,rho^pair(a,s,b,t)>=c_q,rho q`.                       (Q)

No K6 nonparametric formula is treated as a K9 proof.

The budget/sample cube is exhausted as follows.

1. If `ab=0`, the desired right-hand side is zero and minimax risk is
   nonnegative.
2. If `n<16`, then `ab<=1<=4q`, so (Q) gives
   `R_n,rho^pair>= (c_q,rho/4)ab`.
3. If `n>=16` and `a^2+b^2<q`, then
   `ab<q/2`; (Q) gives the stronger `R_n,rho^pair>2c_q,rho ab`.
4. If `n>=16`, `a^2+b^2>=q`, and `ab>0`, the K9 nonparametric testing lower
   applies.

Therefore for every `n>=1` and all four budgets,

`R_n,rho^pair(a,s,b,t)>=c_ab,rho ab`,

where the explicit fixed-rho constant is

`c_ab,rho=min{3m_rho/(8192v0), c_q,rho/4}`

`=min{3m_rho/(8192v0), 3d_rho/32}>0`.                    (1)

The K6 prior and K9 fuzzy priors are never added.  Each separately lower
bounds the same minimax number; the branch argument uses the applicable
bound, equivalently a maximum of valid lower bounds.

At `a=0` or `b=0`, (1) is trivial.  At `a=b=1` the explicit channel and
envelopes remain valid.  At `n=1,15,16` the four cases above have no gap.  As
`v0` tends down to zero or up to `B0^2`, `m_rho` and possibly the constant
may tend to zero; for every fixed strict-interior tuple they remain positive.
No closed-boundary or uniform-in-rho theorem is claimed.
