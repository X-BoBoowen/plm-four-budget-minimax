# Nonparametric Testing Lower

Fix `n>=16` and `s^2>=q=n^-1/2`. The public pair in the budget certificate is
fixed before the label, coordinate, and sign. Define `M_0^N,M_1^N` by mixing
uniformly over the same `2p` latent choices within each label.

All laws in `M_0^N` have target zero; all laws in `M_1^N` have target

```text
Delta=(M/(512v0))s(b wedge s).
```

The mixture certificate gives `TV(M_0^N,M_1^N)<=1/2`. For any estimator,
threshold its output at `Delta/2`. On either testing error the corresponding
absolute loss is at least `Delta/2`. Therefore the equally weighted Bayes
risk satisfies

```text
1/2 E_M0|hat beta|+1/2 E_M1|hat beta-Delta|
 >=Delta/4 {1-TV(M_0^N,M_1^N)}
 >=Delta/8.
```

For every estimator, the supremum over legal laws in this one pair dominates
the Bayes average. Taking the estimator infimum and then using this pair in
the outer pair supremum gives

```text
R_n,rho^pair(a,s,b,t)
 >=Delta/8
 =M/(4096v0) s(b wedge s).
```

The argument uses one minimax number and one common public pair. It neither
adds priors nor exchanges `sup_Gamma inf_delta sup_P`.

