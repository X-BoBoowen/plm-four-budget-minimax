# Ordered Gram and fixed-point audit

## 1. Conventions

For two `r x k` factors `U,V`, `U odot V` is the `r^2 x k`
columnwise Kronecker design whose column `j` is `u_j tensor v_j`, with the
left row index outermost. Columns use the frozen lexicographic `(u,a,c)`
ordering.

All results below include cross-block column pairs. The three Grams are square
`k x k` matrices.

## 2. Within-block inner products

The Walsh columns are orthonormal. Hence

`<q_{a,c},q_{a',c'}><r_{a,c},r_{a',c'}>`

`=<h_a,h_a'><h_c,h_c'>=1{a=a'}1{c=c'}`.

Therefore the within-block `Q odot R` columns are an orthonormal basis of the
`b^2`-dimensional ordered pair space.

Walsh characters form a group under pointwise multiplication:

`h_a circ h_c=b^(-1/2)h_{a xor c}`.

It follows that

`<p_{a,c},p_{a',c'}>=b^(-1)1{a xor c=a' xor c'}`.

Multiplying this by `<h_c,h_c'>` forces `c=c'` and then `a=a'`. Thus

`<p_{a,c} tensor h_c,p_{a',c'} tensor h_c'>`

`=b^(-1)1{a=a'}1{c=c'}`.

The same argument with the `a` index fixed gives the corresponding result for
`P odot Q`.

## 3. Cross-block terms and complete spectra

If `u != u'`, every factor vector from block `u` is orthogonal to every factor
vector from block `u'`. Hence every cross-block pair-design inner product is
zero. Combining all blocks gives

- `(Q odot R)^T(Q odot R)=I_k`;
- `(P odot R)^T(P odot R)=b^(-1)I_k`;
- `(P odot Q)^T(P odot Q)=b^(-1)I_k`.

The complete eigenvalue/multiplicity lists are respectively

- `1` with multiplicity `k`;
- `1/b` with multiplicity `k`;
- `1/b` with multiplicity `k`.

All three minimum eigenvalues are positive, so every frozen normal equation is
unique.

**A3 verdict:** `PASS — EXACT`.

## 4. Three ordered normal equations

Let `D=T_r`. Since all current pair designs vanish whenever either paired row
lies in the missing half, contraction with `D` uses only the reconstructed
first-half diagonal.

### P update

The mode-`P` numerator is the rowwise product `Q circ R`. For column
`(u,a,c)`, this is exactly

`embed_u(h_a circ h_c)=p_{u,a,c}`.

The Gram is `I_k`, so the unique solution is `P^+=P`.

### Q update

Now use `P^+=P`. The mode-`Q` numerator is `P circ R`. Inside a block,

`(h_a circ h_c) circ h_c=h_a circ h_c^2=b^(-1)h_a`,

because every normalized Walsh entry has square `1/b`. Thus the numerator is
`b^(-1)Q`. The Gram is `b^(-1)I_k`, and its unique solution is `Q^+=Q`.

### R update

Using `P^+=P,Q^+=Q`, the numerator is `P circ Q`. Similarly,

`(h_a circ h_c) circ h_a=b^(-1)h_c`,

so the numerator is `b^(-1)R`. The Gram is `b^(-1)I_k`, and the unique
solution is `R^+=R`.

Therefore the exact frozen Gauss--Seidel sweep obeys

`Phi(P,Q,R)=(P,Q,R)`.

This establishes fixedness from all three ordered unique normal equations, not
from stationarity or support reconstruction alone.

**A4 verdict:** `PASS — EXACT`.

## 5. Independent `b=4,L=4` certificate

The exact-rational test instance has

`ell=2`, `s=8`, `r=16`, and `k=32`.

Its independently computed residuals are:

| Certificate | Exact value |
|---|---:|
| supported reconstruction max residual | `0` |
| squared relative loss | `1/2` |
| `Q odot R` Gram residual from `I_32` | `0` |
| `P odot R` Gram residual from `(1/4)I_32` | `0` |
| `P odot Q` Gram residual from `(1/4)I_32` | `0` |
| `P` update residual | `0` |
| `Q` update residual | `0` |
| `R` update residual | `0` |

A deliberately doubled first `P` column is rejected by both a nonzero tensor
reconstruction residual and a nonzero `P`-update residual.

## 6. Gate A terminal disposition

All A1--A5 formal identities, positive loss, Gram nonsingularity, ordered
fixedness, and asymptotic width statements pass. Gate A does not trigger the
construction-false terminal. The constant-menu qualification in A5 is carried
forward and may not be inflated into exact coverage of every real coefficient.
