# Public Pair, Budget, and M1 Certificate

## One pair fixed before the adversary label

For the nonparametric branch freeze

```text
G_mu={0},
G_pi={gamma z_j,sigma: j=1,...,p, sigma in {-1,+1}}.
```

The pair depends only on the public tuple, budgets, and `n`; it is fixed
before the label, latent coordinate, sign, sample, and law. It contains every
propensity truth used by both labels and does not reveal which one is active.

## Outcome budgets

For label zero,

```text
dist_2(mu_0,G_mu)=eta=(a wedge t)/256<=a;
```

for label one the approximation error is zero. The difference class of
`G_mu` is `{0}`, so its localized complexity is zero and it belongs to every
declared outcome stochastic budget `s`, including `s=0`.

## Propensity budgets

Both labels have `pi=z gamma in G_pi`, so their approximation error is zero
and satisfies every declared `b`. The class has at most `2p` elements, its
difference class at most `4p^2`, and each difference is bounded by `2gamma`.

The ceiling obeys

```text
log p<=64Nt^2+log 2.
```

In the nonparametric branch `nt^2>=4`, hence

```text
log(32p^2)
<=256nt^2+log 128
<=258nt^2.
```

Massart's finite-class inequality, used globally and therefore valid for
every localized subset, gives for every radius `r'>=t`

```text
R_{n,P_X}(r'; partial G_pi)
<=2gamma sqrt{2log(32p^2)/n}
<46gamma t.
```

Since `gamma=Mt/4<=t/256`,

```text
sup_{r'>=t} R_n(r';partial G_pi)/(3r')
<=46gamma/3
<=23t/384<t.
```

At `t=0`, `gamma=0`, the class collapses to `{0}`, and the complexity is
exactly zero. Thus exponential `p` does not break the frozen stochastic
budget.

## M1 and measurability

Choose a finite dyadic covariate group with at least `p` nonconstant Walsh
characters. The covariate space and both public classes are finite; list
their elements and repeat the last element to obtain a fixed countable
pointwise-dense representation. Evaluations and all finite empirical
suprema are measurable. This is a legal M1 instance. M1 does not require the
finite dictionary to have polynomial cardinality.

