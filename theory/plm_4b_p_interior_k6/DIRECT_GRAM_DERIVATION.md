# G2 — Independent Direct Finite-Gram Derivation

This calculation begins from the raw six-atom table, not from likelihood
ratios. Write each component mass as

```text
P_l,z(t,r)=Q(t,r)+z C_l(t,r).
```

Direct expansion of the raw products gives the six coefficients

```text
C_0(t,+)=1/2(b_t+a_t c),
C_0(t,-)=1/2(b_t-a_t c),
```

and

```text
C_1(t,+)=1/2[a_t k-b_t(1+d_t)],
C_1(t,-)=1/2[-a_t k-b_t(1-d_t)].
```

Their six-atom sums are zero separately for each label. Direct mass
multiplication therefore yields, for two latent functions `z,z'`,

```text
sum_{t,r} P_l,z(t,r)P_l,z'(t,r)/Q(t,r)
=1+z z' sum_{t,r} C_l(t,r)^2/Q(t,r).
```

The displayed raw coefficient sums are

```text
sum C_0^2/Q
=1/2 sum_{t,r}(b_t+r a_t c)^2/(a_t+r b_t c),
```

and

```text
sum C_1^2/Q
=1/2 sum_{t,r}{r a_t k-b_t(1+r d_t)}^2
                  /(a_t+r b_t c).
```

Thus direct six-atom multiplication gives exactly the independently derived
values `K_0,K_1` in G1.

## Walsh block classification

Now restore `X` and take
`z=sigma phi_j`, `z'=sigma' phi_k`. Orthogonality gives

```text
E_X[zz']= 1   if j=k and sigma=sigma',
          -1  if j=k and sigma=-sigma',
           0  if j!=k.
```

Hence the complete one-observation Gram blocks are

```text
same coordinate, same sign:     1+K_l,
same coordinate, opposite sign: 1-K_l,
different Walsh coordinates:    1.
```

All entries are nonnegative because they are integrals of products of
nonnegative densities. The analytic bound also gives `K_l<=1/196`, so the
sign of `1-K_l` is explicit.

## Tensorization and mixture counting

For `N` iid observations the entries become `(1+K_l)^N`, `(1-K_l)^N`, and
`1`. Among the `(2p)^2` ordered latent pairs there are `2p` same-sign pairs,
`2p` opposite-sign pairs, and `4p(p-1)` different-coordinate pairs.
Therefore

```text
chi^2(M_l^N,Q^N)
=[{(1+K_l)^N+(1-K_l)^N}/2-1]/p.
```

This completes the independent finite-Gram route and agrees with G1 without
assuming that agreement in advance.

