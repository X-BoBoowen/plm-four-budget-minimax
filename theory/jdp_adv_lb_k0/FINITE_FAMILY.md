# JDP-ADV-LB-K0 Exact Finite Family

Status: `EXACT SYMBOLIC — NONEMPTY`

## 1. Index sets and rows

Let `d in 4N`, `m=d/2`, and `b=d/4`. Active blocks are

`I_1={1,...,b}`, `I_2={b+1,...,2b}`.

All other coordinates are zero. For `s in {-1,+1}^b`, let `u^(j,s)` have
entries `s/sqrt(b)` on `I_j` and zero elsewhere. Every such row has unit norm.

Require `T in 2^(b+1)N` and set `q=T/2^(b+1)`. In half `j`, every oriented
row `u^(j,s)` occurs exactly `q` times. Every permutation inside each half is
included. The halves are never interleaved. Hence the number of oriented code
matrices is finite:

`[(T/2)!/(q!)^(2^b)]^2`.

The orientation duplicates some unordered sets because `s` and `-s` give the
same `{-u,+u}`. This is harmless multiplicity, not hidden information.

## 2. Parameters and rewards

For `v in {-1,+1}^m`, define

`theta_v=(gamma/sqrt(m))(v,0_{d-m})`,

with

`gamma=(1/8)d^(5/4)/sqrt(T epsilon)`

and require `T epsilon>=d^(5/2)`. Then

`||theta_v||_2=gamma<=1/8`,

and for a row in either block,

`|<theta_v,u^(j,s)>|
 = gamma |v_{I_j}.s|/sqrt(mb)
 <= gamma sqrt(b/m)=gamma/sqrt(2)<1/2`.

The binary reward law in `FROZEN_MODEL.md` is therefore legal for every
member.

## 3. Exact balanced identities

For the Rademacher cube,

`sum_{s in {+-1}^b} s s^T=2^b I_b`.

Consequently each half has exact Gram

`sum_{t in half j} u_t u_t^T=(T/(2b)) I_{I_j}`.

The absolute-margin mass satisfies, by Cauchy--Schwarz and the same cube
identity,

`sum_t |<theta_v,u_t>| <= T gamma/sqrt(m)`.

Indeed, in each half

`sum_s |v.s| <= sqrt(2^b sum_s(v.s)^2)=2^b sqrt(b)`.

These are whole-half identities. They do not imply that an arbitrary prefix
is well-conditioned; this is why a naive prefix explore/release/exploit proof
is not certified.

## 4. Nonempty decisive sequence

For integers `k>=2`, take

`d_k=4k`, `T_k=2^(d_k)`, `epsilon_k=1`,
`delta_k=1/(100T_k)`.

Then `T_k/2^(b_k+1)=2^(3k-1)` is an integer and
`T_k>=d_k^(5/2)` for all sufficiently large `k` (already true at `d=8`).
Thus the legal parameter set contains an infinite sequence.

## 5. Migration verdict

The family uniquely resolves the old “as evenly as integer rounding permits”
phrase by taking its exactly balanced divisible subfamily while retaining all
allowed row orders. It adds no block, adaptive sequence, hidden code, or
reward mechanism. No Terminal-D inconsistency is present.

