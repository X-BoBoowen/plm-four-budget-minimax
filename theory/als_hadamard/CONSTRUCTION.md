# Frozen block-Walsh construction

## Status

This file audits the immutable K1 construction. It does not modify the frame,
support, width sequence, or sequential ALS map. All claims in Sections 2--5
are exact.

## 1. Indices and dimensions

Let `b=4^m` and let `L` be a fixed positive integer dividing the members of
the chosen asymptotic subsequence. Put

`ell=2^(b/L)`, `s=ell b`, `r=2s`, and `k=ell b^2`.

Columns are ordered lexicographically by `(u,a,c)`, first block `u`, then
Walsh column `a`, then Walsh column `c`. Thus a column index is

`j(u,a,c)=u b^2+a b+c`,

where `0<=u<ell` and `0<=a,c<b`. Block `u` consists of the coordinates
`ub,...,(u+1)b-1` in the first half of `R^r`.

The normalized Walsh matrix satisfies

`h_a(x)=b^(-1/2)(-1)^{<a,x>}`

and the resolution of the identity

`sum_a h_a(x) h_a(y)=1{x=y}`.

The frozen factors are

- `q_{u,a,c}=embed_u(h_a)`;
- `r_{u,a,c}=embed_u(h_c)`;
- `p_{u,a,c}=embed_u(h_a circ h_c)`.

Every factor is zero on coordinates `s,...,2s-1`.

## 2. A1 exact reconstruction

Inside a fixed block, the `(x,y,z)` entry of the represented tensor is

`sum_{a,c} h_a(x)h_c(x)h_a(y)h_c(z)`

`= [sum_a h_a(x)h_a(y)] [sum_c h_c(x)h_c(z)]`

`= 1{x=y}1{x=z}`.

Consequently

`sum_{a,c} (h_a circ h_c) tensor h_a tensor h_c`

`= sum_{x=1}^b e_x tensor e_x tensor e_x`.

Disjoint embeddings have no cross-block tensor contribution. Summing blocks
therefore gives exactly

`T_hat=sum_{j=1}^s e_j tensor e_j tensor e_j`.

No scaling factor is missing: each summand has entries of order `b^(-2)`, and
the two Walsh completeness sums supply the two factors of `b` on a diagonal
entry.

**A1 verdict:** `PASS — EXACT`.

## 3. A2 positive loss

The target is

`T_r=sum_{j=1}^{2s} e_j tensor e_j tensor e_j`.

The `2s` diagonal rank-one tensors are mutually Frobenius orthonormal. Hence

`T_r-T_hat=sum_{j=s+1}^{2s} e_j tensor e_j tensor e_j`,

`||T_r-T_hat||_F^2=s`, and `||T_r||_F^2=2s`. Therefore

`||T_r-T_hat||_F / ||T_r||_F = 1/sqrt(2)`.

The loss is positive for every allowed `m,L`.

**A2 verdict:** `PASS — EXACT`.

## 4. A5 width arithmetic

Using `r=2 ell b`, `ell=2^(b/L)`, and `k=ell b^2`,

`log_2 r=1+log_2 b+b/L`,

and

`k/(r log_2 r)=b/[2(1+log_2 b+b/L)] -> L/2`.

Also

`k/r^2 = 1/(4 ell) = 2^(-b/L-2) -> 0`,

so `k=o(r^2)`.

### Exact constant qualification

For an infinite sequence `b=4^m`, a fixed integer `L` divides all sufficiently
large `b` only when `L` is a power of two. Thus the *exact* attainable limit
constants `L/2` are dyadic; an arbitrary real constant is not attained
exactly. For every predeclared `C>0`, however, one may choose a dyadic `L` with
`C <= L/2 < 2C`. The construction therefore lies at any predeclared constant
**scale** `Theta(C r log_2 r)` within a factor below two, and exactly at limit
constant `C` when `2C` is an admissible integer power of two.

This qualification preserves the formal A5 identities and the required
`k=Theta(r log r), k=o(r^2)` regime; it rejects a stronger, unsupported reading
that every real asymptotic coefficient is represented exactly.

**A5 verdict:** `PASS — EXACT IDENTITIES; CONSTANT-MENU QUALIFICATION RECORDED`.

## 5. Gate-A construction conclusion

A1, A2, and A5 hold analytically. The ordered Gram and three-update unique-
solve checks are given independently in
`theory/als_hadamard/GRAM_AND_FIXED_POINT_AUDIT.md`.
