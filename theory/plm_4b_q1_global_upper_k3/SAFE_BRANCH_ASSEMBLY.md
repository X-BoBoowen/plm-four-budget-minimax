# Safe-Branch Assembly

The only probabilistic inputs to K3 are the two independently certified expected-L1 branch theorems. They are used verbatim and only where their hypotheses hold.

## O-safe

Assume `x<=y` and `bar_s<=eta`. The frozen global rule selects the unchanged O estimator. The O-K2 certificate gives, uniformly over every legal law in the fixed Q1/M1 class pair,

```text
E_P |hat_beta_O-beta(P)| <= C_O (q+T_mu),
T_mu=ay+x^2.
```

Final clipping cannot increase this loss. No assertion is made about the O estimator when `bar_s>eta`.

## R-safe

Assume `y<x` and `bar_t<=eta`. The frozen global rule selects the unchanged R estimator. The R-K1 certificate gives, uniformly over every legal law in the fixed class pair,

```text
E_P |hat_beta_R-beta(P)| <= C_R (q+T_pi),
T_pi=bx+y^2.
```

Final clipping cannot increase this loss. No assertion is made about the R estimator when `bar_t>eta`.

## Interface to deterministic algebra

The selector proof gives `T_selected<=2W`, and the envelope proof gives `W<=24X`. Therefore each safe cell obeys

```text
E_P |hat_beta_Gamma-beta(P)|
 <= max(C_O,C_R) (q+48X).
```

This is an assembly consequence, not a strengthening of either branch theorem. Constants depend only on the already frozen regularity tuple.

