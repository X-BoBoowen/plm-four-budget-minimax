# R6-P04 Proof Probe

## B1 analytic result

Let `q=1-eta in (0,1)`. Away from zero, the exact sample maps are

| Region | `T_A` | `T_B` |
|---|---|---|
| `w>0` | `qw-eta c` | `w` |
| `w<0` | `w` | `qw-eta` |

### No-crossing branch

While the A iterate is positive,

`T_A^k(w_0)=q^k w_0-eta c sum_{i=0}^{k-1}q^i=q^k(w_0+c)-c`.

If this is positive for every `1<=k<=m`, every leading B example in `B^nA^m` is inactive and every trailing B example in `A^mB^n` is also inactive. Both schedules therefore end at `q^m(w_0+c)-c`. Clause 1 is proved.

### Crossing branch

Let `k_*` be the first strict negative A iterate. All remaining A examples are inactive, so both schedules leave the A block at

`w_A=q^{k_*}(w_0+c)-c<0`.

In `B^nA^m`, B occurs while `w_0>0` and is inactive; hence `w_BA=w_A`. In `A^mB^n`, every B iterate remains negative because `qw-eta<0` when `w<0`, and

`T_B^n(w_A)=q^n w_A-eta sum_{i=0}^{n-1}q^i=q^n(w_A+1)-1`.

Thus Clause 2 is proved.

For any negative `w`, `ell_B(w)=1/2(-w-1)^2=1/2(w+1)^2`. Since

`w_AB+1=q^n(w_A+1)`,

we obtain `ell_B(w_AB)=q^(2n)ell_B(w_BA)`, proving Clause 3, including the degenerate zero-loss case `w_A=-1`.

After crossing, both final weights are negative, so every A-example loss is the same `c^2/2`. The average-risk difference is therefore

`n/(m+n) [ell_B(w_A)-ell_B(w_AB)]`

`= n/[2(m+n)] (1-q^(2n))(w_A+1)^2`,

strictly positive for `w_A != -1`. Clause 4 is proved.

**Certificate class:** `ANALYTIC`. The proof is exactly a composition of switched affine maps and hence is routine under the frozen R-F audit; it is not a positive signal.

## Matched-surrogate proof

Both schedules contain the same `m` A examples and `n` B examples, so their static empirical-risk function is identically

`R(w)=[m ell_A(w)+n ell_B(w)]/(m+n)`.

At `w_0>0`, B is inactive and A is active. Consequently

`R'(w_0)=m(w_0+c)/(m+n)` and `R''(w_0)=m/(m+n)`.

The initial value, every static derivative, initialization, update count and step-size multiset match. Under crossing/nondegeneracy, the terminal risk gap proved above is positive. The nonreducibility witness is therefore **analytically valid against the static-risk/Hessian surrogate**.

It does not separate the native process from the switched-system surrogate, which records order and activation mode.

## B2 first-obligation attack

The scalar edge does not compose across width under the Card's assumptions alone. Consider a width-two ReLU network

`f_W(x)=sigma(w_1 x)+sigma(w_2 x)`

with deterministic SGD and identical nonzero initialization `w_1(0)=w_2(0)`. For every example `(x,y)`, if `w_1=w_2`, then the two activation indicators, predictions and gradients are equal. Hence the diagonal

`D={(w_1,w_2):w_1=w_2}`

is an exact invariant of every example map and every schedule.

Take two separated signed feature cones represented by `x=1` and `x=-1`, both with desired output `1`. Width two is sufficient: `(w_1,w_2)=(1,-1)` attains zero loss on both. On the invariant diagonal, however, for every common `w!=0`, one of the two inputs is inactive for both neurons and has loss `1/2`; at `w=0` both do. Thus the average loss on the two targets obeys

`R_D(w)>=1/4`,

while the unrestricted width-two optimum is zero.

Scalar sign-crossing examples can robustly move the *common* weight from one cone to the other, but do not split the two identical neurons. Therefore a collection of scalar gate edges does not imply that distinct neurons occupy distinct feature cones. A diversity, assignment or symmetry-breaking premise is necessary before the activation graph can support the frozen positive schedule theorem.

Such a premise is absent from the Card and forbidden as a post-observation addition. The first B2 implication is refuted.

**Certificate class:** `ANALYTIC COUNTEREXAMPLE` to the frozen edge-composition obligation. The invariant is elementary symmetry, not a field-distinct positive lemma.
