# Budget and M1 Certificate

## One public pair fixed before the label

For the nonparametric branch freeze

```text
G_pi={0},
G_mu={z_j,sigma gamma, z_j,sigma kappa:
      j=1,...,p, sigma in {-1,+1}}.
```

This pair contains the truths for both labels and every latent coordinate and
sign. It is selected before the estimator and does not disclose the label.

## Propensity budgets

For either label,

```text
dist_2(pi_l,G_pi)=eta=(M/4)(b wedge s)<=b.
```

The difference class of `G_pi` is `{0}`, so its localized Rademacher
complexity is zero. It belongs to every declared propensity stochastic
budget `t`, including `t=0`.

## Outcome approximation budget

Both `mu_0=z gamma` and `mu_1=z kappa` lie in the same `G_mu`. Their
approximation errors are zero and therefore satisfy every declared `a`.

## All-radii outcome stochastic budget

The class has at most `4p` functions, its difference class at most `16p^2`,
and every difference is bounded by `2kappa`. In the nonparametric branch,
`Ns^2>=8` and

```text
log p<=64Ns^2+log 2,
log(32p^2)<=129Ns^2=258ns^2.
```

Massart's finite-class bound, even without using localization, yields for
every radius `r'>=s`,

```text
R_{n,P_X}(r';partial G_mu)
 <=2kappa sqrt(2 log(32p^2)/n)
 <46kappa s
 <=(23/64)s^2,
```

because `kappa<=2gamma=s/128`. Hence

```text
R_{n,P_X}(r';partial G_mu)/(3r')
 <=23s/192<s.
```

The calculation deliberately uses complexity sample size `n`, while the
mixture contains `N=2n` observations.

## M1 and measurability

The dyadic covariate space and both public classes are finite. List their
elements and then repeat the final element to obtain fixed countable,
pointwise-dense measurable representations. Evaluation is measurable and all
empirical suprema/infima are finite. Although `p` is exponentially large, it
is a finite mathematical input; M1 imposes no polynomial-size requirement.

At `s=0` the desired P term is zero and no nonparametric pair is needed. The
native `q` lower uses a separate singleton M1 pair, which is legal because
each lower enters the same outer class-pair supremum rather than adding
different Bayes risks.

