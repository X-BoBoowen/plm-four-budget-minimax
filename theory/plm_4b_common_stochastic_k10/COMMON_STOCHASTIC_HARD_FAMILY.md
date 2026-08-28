# Common-Stochastic Hard Family

## Nonparametric branch

Assume `n>=16`, `w=s wedge t>0`, and `w^2>=q=n^-1/2`.  Put

`N=2n`, `A=B0/2`, `gamma=mw/4`, `eta=w/256`,

`Delta=gamma eta/(v+gamma^2)`,

`p=ceil(exp(64Nw^2))`.

Let `D=ceil(log2(p+1))` and let `X` be uniform on the finite group
`{0,1}^D`.  Choose any `p` distinct nonconstant Walsh characters
`phi_1,...,phi_p`.  They satisfy

`E phi_j=0`, `E phi_j phi_k=1{j=k}`.

For each `(j,sigma)`, set `z(x)=sigma phi_j(x)`.  The two labels share

`pi_0(x)=pi_1(x)=z(x)gamma`.

Label 0 has `beta_0=0`, `mu_0(x)=z(x)eta`; label 1 has
`beta_1=Delta`, `mu_1(x)=0`.  Conditional on `(X,T=u)`, `R=Y/A` is a sign
with

`P(R=r|X,T=u)=1/2[1+r(beta_l u+mu_l(X))/A]`.

## One public pair

Before the label, coordinate, sign, or data law is selected, publish

`G_pi={sigma gamma phi_j: j in [p], sigma in {-1,1}}`,

`G_mu={0} union {sigma eta phi_j: j in [p], sigma in {-1,1}}`.

The pair is common to both labels.  Every treatment truth lies in `G_pi`;
the label-0 outcome truth is one nonzero member of `G_mu`, and the label-1
truth is its public zero member.  Hence both approximation errors are exactly
zero and meet every `a,b in [0,1]`.

The learner knows the full finite dictionaries but not the realized
coordinate, sign, or label.  The minimax infimum already ranges over arbitrary
Borel learners that may scan the entire dictionary.

## Target scale

Since `gamma=mw/4`,

`Delta=m w^2/[1024(v+gamma^2)]`

and `gamma^2<=m^2/16`, so

`Delta >= m w^2/[1024(v+m^2/16)]`.

This is the only K10 target separation.  Neither the support, the constants,
nor the family is adjusted after observation.
