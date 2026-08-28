# Singleton-space counterexample to the printed I-stratum lower bound

Status: independently proved for the K0 audit. This file diagnoses the printed theorem; it does not modify a manuscript.

## 1. Printed quantifiers

Master-R6 fixes a standard Borel measurable space before it defines the public pair
\(\Gamma=(\mathcal G_\mu,\mathcal G_\pi)\).  The Q1 supremum ranges over
public pairs on that fixed space; \(\mathcal X\) is not a component of
\(\Gamma\).  Appendix I expressly includes finite spaces.  Thus the one-point
standard Borel space is inside the printed theorem field.

## 2. Uniform estimator on a singleton

Let \(\mathcal X=\{x_0\}\).  Write the two independent halves as
\((T_{1i},Y_{1i})\) and \((T_{2i},Y_{2i})\), \(i=1,\ldots,n\), and put

\[
 D_i=T_{1i}-T_{2i},\qquad E_i=Y_{1i}-Y_{2i},\qquad
 S_n=\sum_{i=1}^nD_i^2.
\]

Because \(\pi_0\) and \(\mu_0\) are constants on a singleton,

\[
 E_i=\beta_0D_i+(\varepsilon_{1i}-\varepsilon_{2i}).
\]

Define

\[
 \widetilde\beta=
 \begin{cases}
 \displaystyle\frac{\sum_iD_iE_i}{S_n},&S_n>0,\\[1ex]
 0,&S_n=0,
 \end{cases}
 \qquad
 \widehat\beta=\Pi_{[-3,3]}(\widetilde\beta).
\]

This is a Borel function of the \(2n\) observations and ignores \(\Gamma\).

### Numerator and conditional centering

The exact identity is

\[
 \sum_iD_iE_i=\beta_0S_n+
 \sum_iD_i(\varepsilon_{1i}-\varepsilon_{2i}).
\]

Conditionally on all treatments, the residuals from distinct observations are
independent and each obeys \(\mathbb E(\varepsilon_{hi}\mid T_{hi})=0\).
The latter follows from the printed
\(\mathbb E(\varepsilon\mid X,T)=0\) because \(X=x_0\) surely.  Hence the
weighted residual sum is conditionally centered.  Moreover,

\[
 \mathbb E\!\left[(\varepsilon_{1i}-\varepsilon_{2i})^2
 \mid T_{1i},T_{2i}\right]\le 2B_0^2.
\]

### Denominator event

For every compatible law, \(T=\pi_0+u\), so
\(\mathbb E D_i^2=2\mathbb E u^2=2v\ge2v_-\).  Also
\(0\le D_i^2\le4B_0^2\).  Hoeffding's inequality therefore gives

\[
 \Pr(S_n<nv_-)
 \le \exp\!\left\{-\frac{nv_-^2}{8B_0^4}\right\}.
\]

On \(S_n\ge nv_-\), conditional Cauchy--Schwarz yields

\[
 \mathbb E\!\left[
 \left.\left|\frac{\sum_iD_i(\varepsilon_{1i}-\varepsilon_{2i})}{S_n}
 \right|\right|T_{1:n,1:2}\right]
 \le B_0\sqrt{\frac{2}{S_n}}
 \le B_0\sqrt{\frac{2}{nv_-}}.
\]

Projection onto \([-3,3]\) cannot increase loss because
\(\beta_0\in[-3,3]\).  On the bad event both target and estimate are in that
interval, so the loss is at most six.  Consequently, uniformly over every
public pair and compatible law on the singleton,

\[
 \mathbb E|\widehat\beta-\beta_0|
 \le B_0\sqrt{\frac{2}{nv_-}}
 +6\exp\!\left\{-\frac{nv_-^2}{8B_0^4}\right\}.
\tag{S.1}
\]

The exponential contribution has a plus sign.  The right side tends to zero.
Because the same rule works for every \(\Gamma\), taking the Q1 outer
supremum does not change (S.1).

## 3. A nonempty budget cell with a nonvanishing printed lower term

For any interior regularity tuple \(0<v_-<B_0^2\), the zero singleton pair
\(\mathcal G_\mu=\mathcal G_\pi=\{0\}\) is admissible at
\((a,s,b,t)=(0,1/2,0,1/2)\).  To witness nonemptiness, take
\(\pi_0=\mu_0=\beta_0=\varepsilon=0\) and
\(u=\pm\sqrt{v_-}\) equiprobably.  All envelopes hold strictly where
required, the treatment residual variance is \(v_-\), and both positive-radius
localized complexities are zero, hence below the declared positive budgets.

At this cell,

\[
 A=\tfrac14,\quad B=\tfrac14,\quad M=\tfrac14,\quad O=P=0,
 \qquad X=AB+M=\frac1{16}+\frac14=\frac5{16}.
\]

The printed lower half of Theorem 1(I) would give
\(\mathcal R\ge c_\rho(n^{-1/2}+5/16)\), whose limit is positive because
\(c_\rho>0\).  This contradicts (S.1).  Therefore G-1 is a confirmed
correctness defect and the printed Theorem 1(I) is false on part of its
explicit domain.

## 4. Boundary ledger

- The argument uses only the printed conditional centering, iid sampling,
  bounded residuals, target range, and \(v_->0\).
- It does not depend on O/P constructions or on an unobserved nuisance truth.
- A denominator rule based on \(S_n\) is enough; target clipping is used only
  to bound loss, never to make a law legal.
- The counterexample attacks arbitrary fixed finite spaces through their most
  extreme case.  It does not attack the proposed fixed-infinite-space theorem.

Disposition: CONFIRMED / BLOCKING for Candidate-C4 as printed.
