# Localized-process lemma field audit

## Hypothesis-by-hypothesis mapping

| Lemma field | K2 witness | Status |
|---|---|---|
| iid observation | one D2 tuple \(Z=(X,T,Y)\) under fixed \(P\) | certified |
| countable class | rational \(\gamma\) times countable represented differences | certified |
| zero in class | \(\gamma=0,f=0\) | certified |
| bounded envelope | \(8B_0\) | certified |
| all-radius local complexity | equation (J.4) with \(r_0=C_\rho(s\vee h_n)\) | certified |
| centered bounded multiplier | \(\varepsilon=Y-\beta_0T-\mu_0(X)\), centered given \(X,T\) | certified by frozen PLM law |
| positive radius floor | \(h_n>0\), including \(s=0\) | certified |
| fixed-\(z\) domain | \(1\le z\le c_\rho n\) | retained |

The proof uses the accepted condition \(c_{\rm rad}>0\) only to express the
derived right side in the lemma's normalization \(c_{\rm rad}r_0R\).
It does not add a lower bound on \(s\), a joint-access oracle, or a new entropy
assumption.

## Constant and radius bookkeeping

Write
\[
 \delta_z=C_\rho(s\vee h_n)+\sqrt{z/n}.
\]
Since \(\bar s=C_{\rm rad}(s\vee h_n)\), fixed-\(\rho\) enlargement gives
\[
 \delta_z\le C_\rho(\bar s+w_z),\qquad w_z=\sqrt{z/n}.
\]
The lemma produces a separate event for each fixed \(z\). Nothing in K2
requires the events to be nested or simultaneous in \(z\).

## Uniformity before fitted substitution

The multiplier and square inequalities are established for every member of
the countable joint core before \((\widehat\beta_0,\widehat\mu)\) is inserted.
The fitted pair is a measurable first approximate minimizer over that same
core. This preserves the direction of quantifiers:
\[
  \{\hbox{uniform event over the core}\}
  \quad\Longrightarrow\quad
  \{\hbox{bound at the fitted index}\}.
\]

## What is not claimed

This audit does not repair the separately frozen literal-zero-radius
presentation issue. It also does not claim a universal joint-class theorem:
the scalar coordinate is controlled here only because exact PLM curvature
identifies \(\gamma\) through \(v\ge v_->0\).

