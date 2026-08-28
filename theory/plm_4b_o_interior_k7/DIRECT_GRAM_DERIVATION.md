# G2 — Independent Raw Finite-Gram Derivation

This route starts with the six raw masses, not with `P/Q`. Write

```text
P_l,z(u,r)=Q(u,r)+z C_l(u,r).
```

Direct expansion of the two raw tables gives

```text
C_0(u,r)=1/2(b_u+r a_u eta/A),
C_1(u,r)=1/2 b_u(1+r Delta u/A).
```

Summing either coefficient over all six atoms gives `sum_u b_u=0`.
Multiplying raw masses before any likelihood simplification therefore gives

```text
sum_{u,r} P_l,z(u,r)P_l,z'(u,r)/Q(u,r)
=1+zz' sum_{u,r} C_l(u,r)^2/Q(u,r).
```

The two coefficient sums are

```text
sum C_0^2/Q
=1/2 sum_{u,r}(b_u+r a_u eta/A)^2
                 /(a_u+r b_u eta/A)
=K_0,

sum C_1^2/Q
=1/2 sum_{u,r} b_u^2(1+r Delta u/A)^2
                 /[a_u(1+r Delta u/A)]
=sum_u b_u^2/a_u
=K_1.
```

The second equality uses the strictly positive outcome factor only after raw
multiplication. This independently confirms the G1 cancellation.

## Walsh block classification

For `z=sigma phi_j` and `z'=sigma' phi_k`, dyadic orthogonality gives

```text
E_X[zz']= 1  if j=k and sigma=sigma',
          -1  if j=k and sigma=-sigma',
           0  if j!=k.
```

Thus the complete one-observation Gram entries are

```text
same coordinate, same sign:     1+K_l,
same coordinate, opposite sign: 1-K_l,
different coordinates:          1.
```

The explicit kernel bounds certify `1-K_l>=0`.

## Tensorization and exact counting

After `N` iid observations these entries become their `N`th powers. Among
the `(2p)^2` ordered latent pairs there are `2p` same-sign diagonal pairs,
`2p` opposite-sign diagonal pairs, and `4p(p-1)` off-coordinate pairs.
Evaluating the uniform-prior quadratic form and subtracting one gives

```text
chi^2(M_l^N,Q^N)
=[{(1+K_l)^N+(1-K_l)^N}/2-1]/p.
```

This is the same finite identity as G1, obtained without copying its
likelihood-ratio calculation. Exact Fraction and corrupted-Gram tests audit
the agreement.

