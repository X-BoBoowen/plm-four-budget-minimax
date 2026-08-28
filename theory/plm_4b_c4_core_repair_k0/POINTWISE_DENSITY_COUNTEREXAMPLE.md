# Pointwise-density counterexample

Status: independently proved for defect M-01.  The counterexample separates
product-topology closure from sequential pointwise approximation and from
population \(L_2\) approximation.

## 1. Four non-equivalent assertions

For a representation \(R\subset\mathcal G\subset\mathbb R^\mathcal X\):

1. Product-topology density means every finite-coordinate neighborhood of
   every \(g\in\mathcal G\) meets \(R\).
2. Sequential pointwise density means that for every \(g\in\mathcal G\)
   there is a sequence \((r_k)\subset R\) with \(r_k(x)\to g(x)\) for every
   \(x\).
3. Sequential approximability is the preceding existence assertion without
   claiming that one enumeration order itself converges.
4. Population-infimum preservation means
   \(\inf_{r\in R}\|r-f\|_{L_2(P)}=
     \inf_{g\in\mathcal G}\|g-f\|_{L_2(P)}\)
   for the relevant truths and laws.

The printed phrase “countable pointwise-dense representation” naturally
denotes item 1.  Appendix A then invokes dominated convergence as if item 2
had been assumed.  Product spaces over uncountable index sets need not be
sequential, so this implication is invalid.

## 2. Construction

Let \(\mathcal X=[0,1]\) with its Borel sigma-field and Lebesgue probability
\(P\).  Let \(\mathcal B\) be the countable collection of finite unions of
intervals with rational endpoints whose total Lebesgue measure is at most
\(1/2\).  For \(B\in\mathcal B\), put

\[
 g_B=\mathbf 1_{[0,1]\setminus B}.
\]

Set \(R=\{g_B:B\in\mathcal B\}\) and
\(\mathcal G=R\cup\{0\}\).  All functions are Borel measurable and bounded
by one; \(R\) is countable.

## 3. Zero is a product-topology closure point

A basic neighborhood of zero constrains the values on only finitely many
points \(F=\{x_1,\ldots,x_k\}\).  Choose rational-endpoint intervals around
those points with total length below \(1/2\), and let their union be \(B\).
Then \(g_B(x)=0\) for every \(x\in F\).  Thus every such neighborhood meets
\(R\), and zero lies in the pointwise/product-topology closure of \(R\).
Every other element of \(\mathcal G\) already belongs to \(R\).  Hence
\(R\) is pointwise-topologically dense in \(\mathcal G\).

## 4. No sequence and no population transfer

For every \(B\in\mathcal B\),

\[
 \|g_B\|_{L_2(P)}^2=P([0,1]\setminus B)\ge\frac12.
\]

Consequently, for truth \(f=0\),

\[
 \inf_{g\in\mathcal G}\|g-f\|_2=0,
 \qquad
 \inf_{r\in R}\|r-f\|_2\ge\frac1{\sqrt2}.
\]

There cannot even be a sequence \(g_{B_k}\to0\) pointwise.  Such convergence
would imply \(\mathbf 1_{B_k}(x)\to1\) for every \(x\); bounded dominated
convergence would then give \(P(B_k)\to1\), contradicting
\(P(B_k)\le1/2\).  Boundedness therefore does not start dominated
convergence; a convergent sequence is the missing premise.

## 5. Exact point of failure in the upper proof

- Before (B.7), the proof requires a deterministic represented
  \(g_\pi\) with \(\|g_\pi-\pi_0\|_2\le b+\eta\).  Full-class approximation
  alone does not supply it in this example.
- Before (B.9), lines 274--278 require a represented \(g^\circ\) with
  \(\|g^\circ-\mu_0\|_2\le a+\eta\).  The same transfer fails.
- Countability still makes empirical infima and the first qualifying index
  measurable.  It does not repair the missing population comparator.
- On each fixed finite sample, a representer can even be chosen to vanish on
  all observed covariates.  This shows why empirical fit alone cannot certify
  the needed population \(L_2\) approximation.

Disposition: CONFIRMED / BLOCKING for the printed M1 interface, with a local
repair available through an explicit sequential representation condition.
