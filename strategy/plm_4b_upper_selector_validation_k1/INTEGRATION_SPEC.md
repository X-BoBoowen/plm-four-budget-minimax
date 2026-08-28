# Exact Bounded Integration Specification

## Authorization boundary

This is a future-edit specification only. It does not edit or authorize edits
to Master-R8-R1 or Candidate-C6-R1. A later PI decision must create new derived
Master/Candidate directories and run proof/build regression.

Every replacement below is confined to Candidate-C6-R1
`appendices/B_upper_proof.tex` and its byte-identical future Master copy.
No theorem statement, rate, quantifier, model assumption, title, source claim,
bibliography entry, or figure may change.

## I1 — replace the Appendix B opening constant paragraph

Replace current lines 8--17 (the generic `h_n,bar s,bar t` and finite-maximum
paragraph) by:

```latex
Throughout, every unnamed proof constant depends only on the fixed tuple
\(\rho\).  Put
\[
 C_f=1+\frac{B_0}{\sqrt{v_-}},\qquad
 C_J=1+3C_f+\frac{B_0}{c_{\rm rad}\sqrt{v_-}}.
\]
Let \(K_{1,\star}\) be the maximum of the primitive radius constants in
Lemma~\ref{lem:localized-process} for the finitely listed public-difference,
joint-class, multiplier, and square-process calls in this appendix, before
any fitted index is substituted.  Fix
\[
 C_{\rm rad}:=1+K_{1,\star}(1+C_J),\qquad
 K_\lambda:=1,\qquad K_d:=8.
\]
Also put
\[
 B_\pi=B_0+B_{\mathcal G},\qquad
 B_{\rm all}=B_0+4B_{\mathcal G},\qquad
 \vartheta_\rho=\frac{B_\pi}{8},\qquad
 \delta_\rho=\frac{\vartheta_\rho}{C_{\rm rad}}.
\]
These quantities are fixed before \(n,(a,s,b,t),\Gamma,P\), and the data;
they are never enlarged or redefined by a later proof constant.  Finally set
\[
 h_n=\sqrt{\frac{\log(en)}n},\quad
 \bar s=C_{\rm rad}(s\vee h_n),\quad
 \bar t=C_{\rm rad}(t\vee h_n),\quad
 \rho_n=n^{-6},\quad \tau_n=n^{-12}.
\]
```

Delete later duplicate definitions of `B_pi` and `B_all`, replacing them by
“recall `B_pi`” and “recall `B_all`”.

## I2 — make the joint radius coefficient explicit

In the B.8 joint localization paragraph, replace the generic
`r_{0,mu}=C_rho(s vee h_n)` construction by:

```latex
If \(j=\gamma T+f(X)\) and \(\|j\|_2\le R\), then
\[
 |\gamma|\le R/\sqrt{v_-},\qquad \|f\|_2\le C_fR.
\]
For \(R\ge r_{0,\mu}:=C_J(s\vee h_n)\), (A.1) therefore gives
\[
 \mathfrak R_{n,P}(R;\mathcal J_\mu)
 \le\left\{\frac{B_0}{\sqrt{v_-}}h_n
            +3c_{\rm rad}C_fs\right\}R
 \le c_{\rm rad}r_{0,\mu}R.
\]
```

This prevents `C_J` from being inferred later from `C_rad`.

## I3 — rename every proof-only comparator slack

At current lines 243--252 and 297--326, use
`\varepsilon_{\rm cmp}>0` (with branch-specific subscripts if both appear in
one paragraph) for deterministic near-best comparators. In the B.9 block use:

```latex
For arbitrary \(\varepsilon_{\rm cmp}>0\),
Lemma~\ref{lem:sequential-density-transfer} supplies deterministic represented
comparators \(\beta^\circ\in\mathbb Q\cap[-3,3]\) and
\(g^\circ\in\mathcal G_\mu\) satisfying
\[
 |\beta^\circ-\beta_0|\le\varepsilon_{\rm cmp},\qquad
 \|g^\circ-\mu_0\|_2\le a+\varepsilon_{\rm cmp}.
\]
```

End the proof with:

```latex
The resulting scalar tail inequality is uniform in the positive comparator
slack.  Letting \(\varepsilon_{\rm cmp}\downarrow0\) by continuity of the
tail events proves (B.9).  This proof-only slack is not an estimator tuning
parameter.
```

The symbol `eta` must not remain anywhere in Appendix B.

## I4 — insert the empirical initial-fit corollary after B.9

Insert:

```latex
\paragraph{Empirical initial-fit radii.}
Let \(K_{\rm sq}\) be the maximum, after the preceding radius rescaling, of
the square-process coefficients for the represented treatment and outcome
difference cores, and put
\[
 c_{\rm sq}=K_{\rm sq}+\sqrt{K_{\rm sq}},\qquad
 L_\pi=K_5+c_{\rm sq}+B_\pi+2,\qquad
 L_\mu=K_6+c_{\rm sq}+B_\pi+2.
\]
The square-process event is uniform over each countable difference core before
the fitted index is inserted and implies
\(\|f\|_n\le\|f\|_2+c_{\rm sq}\Delta\).  For a deterministic comparator
residual \(r\), bounded by \(B_\pi\), Bernstein gives
\(\|r\|_n\le\|r\|_2+B_\pi\sqrt{z/n}\).
Consequently, for every positive comparator slack,
\[
 \|\widehat\pi-\pi_0\|_n
 \le L_\pi\{y+\bar t+\sqrt{z/n}+\rho_n\}
      +2\varepsilon_{\rm cmp},
\]
and
\[
 |\widehat\beta_0-\beta_0|+\|\widehat\mu-\mu_0\|_n
 \le L_\mu\{x+\bar s+\sqrt{z/n}+\rho_n\}
      +2\varepsilon_{\rm cmp}.
\]
For each display the failure bound is independent of the slack.  Taking
\(\varepsilon_{\rm cmp}\downarrow0\) in the scalar tail probabilities,
rather than intersecting comparator-specific events, yields the same displays
without the final slack terms.  Denote these exact empirical events by
\((E_\pi)\) and \((E_\mu)\).
```

It is forbidden to say that infinitely many comparator Bernstein events were
added to one finite event.

## I5 — replace O tuning and safe-cell text

Replace current B.10 opening by:

```latex
Put
\[
 d_\pi=\min\{B_\pi,8(y+\bar s+\rho_n)\},\qquad
 \lambda_O=(\bar s/d_\pi)^2.
\]
On the O-safe cell
\[
 x\le y,qquad \bar s\le\vartheta_\rho,
\]
both arguments in the minimum are at least \(8\bar s\).  Hence
\[
 d_\pi\ge8\bar s,qquad0<\lambda_O\le1/64<1/16.
\]
```

Before B.13 insert the empirical/cap bridge:

```latex
On \(D_0\ge v_-/2\),
\[
 \|\widetilde a-a_0\|_n
 \le\left(\frac2{v_-}+\frac{4B_0^2}{v_-^2}\right)
       \|\widehat\pi-\pi_0\|_n.
\]
If the cap in \(d_\pi\) is inactive, \((E_\pi)\) and
\(\bar t\le C_{\rm rad}y+\bar s\) bound the deterministic part by a fixed
multiple of \(d_\pi\).  If the cap is active, the pointwise envelope gives
\(|\widehat\pi-\pi_0|\le B_\pi=d_\pi\).  Thus, including cap equality,
\[
 \|\widetilde a-a_0\|_n\le K_8^*\{d_\pi+\sqrt{z/n}\}.
\]
```

## I6 — make the O zero-vector branch and clipping piecewise

Replace current lines 365--377 and the raw-output sentence by:

```latex
If \(T_{1:n}=0\), set
\[
 \widehat a:=0,qquad \widehat\beta_O^{\rm raw}:=0.
\]
On \(T_{1:n}\ne0\), use the first largest-magnitude coordinate, the rational
chart (B.11), and the first \(\tau_n\)-minimizer to define \(\widehat a\), and
put
\[
 \widehat\beta_O^{\rm raw}=P_1\{(Y-\widehat\mu)\widehat a\}.
\]
Finally define
\[
 \widehat\beta_O=\Pi_{[-3,3]}(\widehat\beta_O^{\rm raw}).
\]
Moreover,
\[
 \Pr(T_{1:n}=0)\le\exp\{-nv_-/B_0^2\},
\]
and its expected clipped-loss contribution is at most
\(3(2e,v_-/B_0^2)^{-1/2}n^{-1/2}\).
```

All B.18/B.20 occurrences of the unadorned O symbol then refer to this clipped
output; the five-term identity continues to be stated for the raw output on
the nonzero-vector branch.

## I7 — replace R tuning and insert its empirical/cap bridge

Replace the R opening by:

```latex
Put
\[
 d_{\rm all}=\min\{B_{\rm all},8(x+y+\bar t+\rho_n)\},\qquad
 \lambda_R=(\bar t/d_{\rm all})^2.
\]
On the R-safe cell \(y<x\), \(\bar t\le\vartheta_\rho\), both arguments in
the minimum are at least \(8\bar t\), so
\[
 d_{\rm all}\ge8\bar t,\qquad0<\lambda_R\le1/64<1/16.
\]
```

Before the R objective comparison insert:

```latex
The exact decomposition
\[
 \widetilde m-m_0=(\widehat\beta_0-\beta_0)\widehat\pi
 +\beta_0(\widehat\pi-\pi_0)+(\widehat\mu-\mu_0)
\]
and \((E_\pi)\)--\((E_\mu)\), together with
\(\bar s\le C_{\rm rad}x+\bar t\) on \(y<x\), give
\[
 \|\widetilde m-m_0\|_n
 \le L_R\{x+y+\bar t+\rho_n+\sqrt{z/n}\}.
\]
If the cap is inactive, the deterministic base is a fixed multiple of
\(d_{\rm all}\); if active, the pointwise envelope gives
\(|\widetilde m-m_0|\le B_{\rm all}=d_{\rm all}\).  Hence, including equality,
\[
 \|\widetilde m-m_0\|_n\le K_m^*\{d_{\rm all}+\sqrt{z/n}\}.
\]
```

Immediately after the raw R ratio define
`\widehat\beta_R=\Pi_{[-3,3]}(\widehat\beta_R^{\rm raw})`; B.29/B.30 then
refer to this clipped symbol.

## I8 — replace final selector and fallback symbols

Replace current lines 718--756 by:

```latex
Define
\[
 I_O=\mathbf1\{x\le y,\ \bar s\le\vartheta_\rho\},\qquad
 I_R=\mathbf1\{y<x,\ \bar t\le\vartheta_\rho\},
\]
and
\[
 \widehat\beta_\Gamma=I_O\widehat\beta_O+I_R\widehat\beta_R.
\]
When both indicators vanish the value is zero.  Ties go to O and safe
equalities remain safe.  For the fallback use the already frozen
\(\delta_\rho=\vartheta_\rho/C_{\rm rad}\).  If
\(h_n>\delta_\rho\), then \(\delta_\rho^2<h_n^2\le2q\).  If
\(h_n\le\delta_\rho\) and the O-oriented cell is unsafe, then
\(s>\delta_\rho\); either \(t\ge s/2\) and \(M\ge s^2/4\), or
\(t<s/2\) and \(x\le y\) imply \(P>s^2/2\).  The R-oriented argument is
the exact mirror.  Consequently, on every unsafe cell,
\[
 |0-\beta(P)|\le12\delta_\rho^{-2}(q+X).
\]
```

## I9 — required mutation and regression gates

A future integration must fail if any of the following occurs:

1. an unbound `eta` remains or comparator slack enters an estimator field;
2. `K_d,K_lambda,vartheta_rho`, or `C_rad` is enlarged after branch
   definitions;
3. a truth error is inserted directly into a public difference-class event;
4. comparator slack is removed by claiming one infinite intersection event;
5. raw branch notation is used in a clipped tail bound without the
   nonexpansive projection step;
6. the zero-treatment-vector branch leaves `hat a` or the O raw output
   undefined;
7. theorem statements, rates, quantifiers, assumptions, bibliography, or
   learner information change.

Successful integration must replay B.12--B.30, the four-cell assembly, all
`n>=1`, all-zero budgets, cap equality, safe equality, and the fixed-`Gamma`
Q1 order before a new Master/Candidate can be designated controlling.

