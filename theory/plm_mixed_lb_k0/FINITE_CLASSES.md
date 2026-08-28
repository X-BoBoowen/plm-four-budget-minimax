# Exact Finite Public Classes

Status: `EXACT`.

## Walsh dictionary and scaling

The covariate space is `[0,1]`; hence `d=1` for every `n`. The finite dyadic resolution grows only to supply

\[
p=\left\lceil e^{4(2n)\rho^2}\right\rceil
\]

orthonormal sign-valued Walsh functions. The class sparsity is `k=1`.

## Outcome side

\[
G_\mu=\{0\},
\qquad
F_\mu=\{0\}\cup
\{\sigma\rho\phi_j:j\in[p],\ \sigma\in\{-1,+1\}\}.
\]

Thus `|F_mu|=2p+1`. The class contains all null outcome functions and the common alternative function `0`. Its single supplied black-box class is the public singleton `G_mu`.

## Propensity side

\[
F_\pi=G_\pi
=\{\sigma\gamma\phi_j:j\in[p],\ \sigma\in\{-1,+1\}\},
\qquad \gamma=\frac{\rho}{64}.
\]

Thus `|F_pi|=|G_pi|=2p`; every member is a one-sparse signed Walsh combination.

## Public-description audit

Before seeing data, the estimator is given:

- `rho`, `alpha`, `p`, and the rule selecting the first `p` Walsh functions;
- the complete rules defining `F_mu,G_mu,F_pi,G_pi`;
- the four numerical budgets `(rho,0;0,rho)`.

The null and alternative use the same descriptions and the same number `2p` of mixture components with the same weights. The latent coordinate and sign are not public.

## No hidden structural assumption

Walsh sparsity is only a finite lower-bound witness inside the source's outer supremum over nuisance classes. It is not imposed as an assumption on a proposed estimator or on the full four-budget model.
