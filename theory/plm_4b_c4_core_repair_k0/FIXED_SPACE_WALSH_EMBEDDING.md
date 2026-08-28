# Fixed-space Walsh embedding certificate

Status: proved for repair option X1.  This is a theorem-field audit asset, not
an implemented manuscript correction.

## Lemma (all finite Walsh experiments inside one fixed infinite space)

Fix an infinite standard Borel measurable space \((\mathcal X,\mathcal A)\).
For every integer \(m\ge1\), let
\(G_m=(\mathbb Z/2\mathbb Z)^m\).  There exist pairwise disjoint measurable
finite sets \(S_m\subset\mathcal X\) and bijections
\(\iota_m:G_m\to S_m\) such that, for every
\(1\le p\le2^m-1\), one can define a probability \(P_{m}\) and bounded
measurable functions \(\phi_{m,1},\ldots,\phi_{m,p}:\mathcal X\to[-1,1]\)
with

\[
 \mathbb E_{P_m}\phi_{m,j}=0,qquad
 \mathbb E_{P_m}\phi_{m,j}^2=1,qquad
 \mathbb E_{P_m}(\phi_{m,j}\phi_{m,k})=0\quad(j\ne k).
\]

Every finite public class built algebraically from these characters has the
same envelope, population Gram matrix, difference-class localized
Rademacher complexity, and finite representation as the corresponding class
on \(G_m\).

## Proof

### Measurable allocation

The disjoint union \(\bigsqcup_{m\ge1}G_m\) is countably infinite.  Every
infinite standard Borel space contains a countably infinite set of distinct
points, and every singleton is Borel.  Select an injection

\[
 \iota:\bigsqcup_{m\ge1}G_m\longrightarrow\mathcal X.
\]

Set \(S_m=\iota(G_m)\) and let \(\iota_m\) be the restriction.  Each
\(S_m\) is finite and Borel, and the sets are disjoint.  This works both when
\(\mathcal X\) is countably infinite and when it is uncountable; no
uncountability or topology beyond the standard Borel sigma-field is used.

### Distribution and extended characters

Let \(P_m\) be uniform on \(S_m\).  Enumerate distinct nonzero vectors
\(a_1,\ldots,a_p\in G_m\), and define

\[
 \phi_{m,j}(x)=
 \begin{cases}
 (-1)^{\langle a_j,\iota_m^{-1}(x)\rangle},&x\in S_m,\\
 0,&x\notin S_m.
 \end{cases}
\]

The function is measurable because it has finitely many level-set atoms on a
Borel finite support and is zero elsewhere.  It is bounded by one.  The
standard character identities on the finite group give

\[
 2^{-m}\sum_{g\in G_m}(-1)^{\langle a_j,g\rangle}=0,
 \qquad
 2^{-m}\sum_{g\in G_m}
 (-1)^{\langle a_j+a_k,g\rangle}=\mathbf 1\{j=k\}.
\]

These are exactly the displayed mean and Gram assertions under \(P_m\).

### Public classes, representations, and all-radius complexity

Let \(\mathcal F_m\) be any finite dictionary used by the original lower
experiment, with every element obtained from the characters by the same
finite scalar amplitudes and algebraic operations.  Extend every element by
the same zero-off-support rule.  Under an iid \(P_m\) sample, the evaluation
vector has exactly the same law as under a uniform \(G_m\) sample.  Hence, for
every radius \(r>0\),

\[
 \mathfrak R_{n,P_m}(r;\Delta\mathcal F_m)
 =\mathfrak R_{n,\mathrm{Unif}(G_m)}(r;\Delta\mathcal F_m^{\rm original}).
\]

The equality is distributional and holds at every positive radius, not only
on a grid.  Envelopes and \(L_2\) norms are likewise identical.  Because the
class is finite, choosing the class itself as its countable representation
satisfies both the printed M1 coding requirements and the proposed
sequential representation requirement.  Singleton/zero classes used at zero
budgets retain identically zero difference complexity.

### Dependence and fixed ambient space

The integers \(m\), \(p\), and the law \(P_m\) may depend on \(n\) and the
declared budget cell exactly as the Q1 lower construction permits.  The
ambient measurable space and its sigma-field do not change.  Only a law and a
public pair on that already-fixed space change.  Thus the q, P, O, ab, and M
hard pairs can be different outer-supremum witnesses while all remain objects
on the same \(\mathcal X\).

The entire dictionary, its support, and the injection are public before the
sample and before the latent coordinate/sign.  The latent label selects a law
inside a fixed public family; it does not select or reveal the class.  No
hidden label is added to the learner interface.

## Compatibility with the other theorem components

- Upper bound: it was proved on every standard Borel space; restricting the
  theorem field to a fixed infinite one only narrows its domain.
- E stratum: emptiness for \(v_->B_0^2\) follows from \(|u|\le B_0\) and is
  independent of covariate cardinality.
- S stratum: its upper proof remains unchanged.  Its singleton lower law can
  be placed on the fixed infinite space by taking \(P_X\) to be a point mass
  and using zero public functions.
- q lower: the scalar witness likewise uses a point-mass \(P_X\) on the same
  space.
- Q1: \(\Gamma\) still ranges over class pairs on one fixed
  \(\mathcal X\); \(\mathcal X\) is not inserted into \(\Gamma\) and the
  order \(\sup_\Gamma\inf_{\delta_\Gamma}\sup_P\) is unchanged.

## Hostile boundary audit

| Attack | Result |
|---|---|
| Countably infinite ambient space | Pass: the countable disjoint union embeds. |
| Uncountable ambient space | Pass: it contains a countably infinite Borel subset. |
| Supports overlap across sample sizes | Harmless even if allowed; the proof uses disjoint supports to remove the issue. |
| Zero budgets | Pass through singleton difference classes of exact zero complexity. |
| \(p=1\) | Pass with \(m=1\) and the unique nonzero character. |
| Non-full-support \(P_X\) | Allowed by the model; every identity is under the declared \(P_X\). |
| Values outside finite support | Zero extension is measurable and envelope-safe; it has no effect under \(P_m\). |
| Latent-label leakage | None: support and dictionary precede the label. |

Conclusion: X1 is mathematically certified for both countably infinite and
uncountable fixed standard Borel spaces.  It changes the theorem domain by
excluding finite ambient spaces, but does not change the rate, Q1 order,
loss, hard mechanisms, or constants other than the already allowed
\(\rho\)-dependence.
