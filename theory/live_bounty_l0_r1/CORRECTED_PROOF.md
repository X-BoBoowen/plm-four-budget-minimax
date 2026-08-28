# Corrected proof attempt

Status: `WITHDRAWN / REPAIR FAILED AT THE BASE-MECHANISM PREMISE`.

## 1. Admissible always-run construction

The only attempted repair replaces the original threshold-count branch by

\[
\widehat h_j=B(S_j)\qquad(j=1,\ldots,k)
\]

for every block input \(S_j\), including \(S_j=\varnothing\), with one fixed
public parameter tuple.  No sample count selects an output law.

This formula is well-defined only if \(B\) is a single all-length mechanism.
The primary source audit does not provide such a \(B\).  Consequently the
attempt cannot instantiate the formula and stops here.

## 2. Privacy implications that are valid conditionally

These calculations record what would follow from the missing premise; they do
not manufacture it.

For an add/remove neighboring pair of full samples, exactly one block input is
an add/remove neighbor and all other block inputs are identical.  If each
coordinate used the same all-length
\((\varepsilon_0,\delta_0)\)-DP map, parallel composition/post-processing
would make the vector add/remove
\((\varepsilon_0,\delta_0)\)-DP.

For substitution neighbors \(S,S'\), introduce \(T\) obtained by deleting the
changed record from \(S\), then insert the replacement to obtain \(S'\).  For
every event \(E\),

\[
\begin{aligned}
\Pr[A(S)\in E]
&\le e^{\varepsilon_0}\Pr[A(T)\in E]+\delta_0\\
&\le e^{2\varepsilon_0}\Pr[A(S')\in E]
 +(1+e^{\varepsilon_0})\delta_0.
\end{aligned}
\]

Thus the frozen choices
\(\varepsilon_0=\varepsilon/2\) and
\(\delta_0=\delta/(1+e^{\varepsilon/2})\) give substitution
\((\varepsilon,\delta)\)-DP.  This includes a cross-block substitution: the
intermediate deletion changes the old block and the insertion changes the new
block.  The path calculation, not a false one-block parallel-composition
claim, controls it.

The original proof could not use this implication because its count branch is
not known add/remove private.  The explicit R1 counterexample shows the generic
failure.

## 3. Accuracy implications that are valid conditionally

Let \(q_j=\Pr[J=j]\) and \(M_j=|S_j|\).  Conditional on \(M_j=m\), the
ordered observations in block \(j\) are \(m\) i.i.d. samples from
\(P(\cdot\mid J=j)\).  One proof is to condition on the set of indices whose
block label is \(j\): independence of the original draws factors the
conditional law, and averaging over index sets of the same size does not
change that product law.

For light blocks \(q_j<\alpha/(2k)\), arbitrary predictions contribute less
than \(\alpha/2\) in total.  For a heavy block,
\(q_j\ge\alpha/(2k)\), and the displayed global lower bound gives

\[
\mu_j=nq_j\ge\max\{2m_0,8\log(2k/\beta)\}.
\]

Hence

\[
\Pr[M_j<m_0]
\le\Pr[M_j<\mu_j/2]
\le e^{-\mu_j/8}
\le \beta/(2k).
\]

A union bound over heavy blocks costs at most \(\beta/2\).  If the **same**
base map had its promised accuracy for every realized \(m\ge m_0\), a second
union bound would cost at most \(\beta/2\); conditional errors at most
\(\alpha/2\) on all heavy blocks would contribute at most \(\alpha/2\).
Together with light blocks this yields error \(\alpha\).

The emphasized all-\(m\) premise is absent.  A guarantee for one configured
sample length, or a different learner for every length, is insufficient.

## 4. Exact failure point

Before any parallel-composition inequality can be applied, R1 must compare
\(B(S)\) and \(B(S\cup\{z\})\) for all lengths, including empty/small inputs.
Yan's Algorithm 2 is typed only at a configured partition length and its
Theorem 10 proves fixed-length entry replacement.  Therefore those two random
variables are not supplied by one audited source mechanism.  The padding
alternative violates the i.i.d. premise of the source's accuracy proof.

No finite corrected privacy theorem is proved.  No runtime statement is made
from any sample-complexity theorem.

