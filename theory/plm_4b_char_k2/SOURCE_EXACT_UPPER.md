# Source-Exact Current Upper Reconstruction

Reconstruction date: `2026-08-14`, before K2 proof, checker, or new search.

## Appendix A.1

Visual and text-level inspection of Gu--Yin--Cai--Fan Theorem A.1 confirms

\[
m(n,(a,s),(b,t))
\lesssim q+\min\{a+s^2,(a+s)(b+t)\}
\]

for every four-budget tuple in `[0,1]^4`, in the exact `2n`-tuple,
expected-absolute-risk, public-class minimax experiment. The same theorem
states

\[
m\gtrsim q+(a+s^2)(b+t^2)+(s\wedge t)^2.
\]

## TAME-2

Visual and text-level inspection of TAME Theorem 3.1, Condition 3.2, and
Corollary 3.2 confirms that

\[
\delta_\mu=a+s,\qquad \delta_\pi=b+t,
\]

and the nuisance remainder is bounded, with high probability, by

\[
\min\{a(b+t)+(a+s)^2,\ b(a+s)+(b+t)^2\}
+R_{\rm TAME-2},
\]

where `R_TAME-2=o(n^-1/2)` under the additional consistency condition
`a+s+b+t=o(1)`. The branch tuning and initial fits use the second sample;
the public classes satisfy the paper's HCS condition.

Thus the formula

\[
q+\min\{A,D,T_\mu,T_\pi\}+o(q)
\]

is a current asymptotic upper candidate only on jointly consistent sequences,
after clipping/integration and uniform-minimax conversion are audited. It is
not a source statement over all of `[0,1]^4`.

## Frozen disposition

No symbol was changed to favor `L_star`. `T_mu` and `T_pi` are the literal
Corollary 3.2 substitutions. The assumption mismatch is part of Gate 5 and
cannot be erased if the algebraic gate passes.

