# Current Gap Reproduction

## Controlling source

The controlling file is Candidate-C6-R1
`appendices/B_upper_proof.tex`, SHA-256
`4E01DBE8CC7F5850BB7624FC8CF120177C71E825BBE1CECBF29C0380BAE47145`.
No manuscript file was modified.

## G1 — overloaded comparator/selector symbol

At lines 297--326, B.9 chooses arbitrary `eta>0` for deterministic
represented comparators and explicitly sends it to zero after the uniform
population inequality. At lines 342--343, 553--554, and 718--754 the same
unrebound symbol is used as a positive public safe-cell threshold and then as
`delta=eta/C_rad` in the fallback.

The Candidate never states `eta=eta(rho)>0`, never fixes it before the budget
cell and law, and never separates it from the proof-only comparator. Therefore
the text specifies a family of possible rules rather than one element of the
fixed-`Gamma` Borel infimum in (A.2)/(Q1).

## G2 — incomplete tuning order

Lines 334--343 and 543--554 define

\[
 d_\pi=\min\{B_\pi,K_d(y+\bar s+\rho_n)\},\quad
 \lambda_O=K_\lambda(\bar s/d_\pi)^2
\]

and their R counterparts, then assert that unspecified fixed choices give
`d>=K_d r` and `lambda<=1/16`. The necessary conditions are

\[
 \eta_{\rm sel}\le B_\pi/K_d,\qquad
 K_\lambda/K_d^2\le1/16.
\]

The opening sentence that later constants may be replaced by a finite maximum
does not impose these relations before the estimator is defined and permits a
backward retuning interpretation. `C_rad` is also used in lines 10--13 without
an explicit current-field construction.

## G3 — population/empirical jump

- (B.7), lines 253--256, controls `||hat pi-pi_0||_2`.
- (B.9), lines 321--324, controls
  `|hat beta_0-beta_0|+||hat mu-mu_0||_2`.
- (B.13), lines 396--407, requires `||hat pi-pi_0||_n` to control
  `||tilde a-a_0||_n` but cites only (B.7).
- The R comparison, lines 582--590, requires
  `||tilde m-m_0||_n` but cites only population conclusions and a generic
  conditional square-concentration phrase.

The fitted truth-differences are not themselves public difference-class
elements, so a direct substitution into (B.4) would be invalid. They must be
split into a represented fitted difference plus a deterministic truth
comparator.

## G4 — incomplete zero-sample/raw/clipped definition

Lines 365--377 build `hat a` only when the D1 treatment vector is nonzero and
say merely that the branch returns zero otherwise. Lines 441--452 then define
the raw O output unconditionally through `hat a`. Likewise, lines 441 and 629
name raw O/R outputs, while (B.18), (B.20), (B.29), and (B.30) silently drop
the `raw` superscript; clipping appears only at final assembly. The intended
rule is recoverable, but the source does not give one complete piecewise
definition.

## Exact old-interpretation counterexample

Take a point-mass covariate law, public singleton classes `{0}`, budgets
`(a,s,b,t)=(0,0,0,0)`, `pi_0=mu_0=0`, `beta_0=1`, `epsilon=0`, and

\[
 T=u\in\{-\sqrt{v_-},+\sqrt{v_-}\}\quad\text{equiprobably},\qquad Y=T,
\]

in the strict-interior field `0<v_-<B_0^2`. All envelopes, centering,
variance, M1, positive-radius complexity, and compatibility requirements hold.
Here `X=0` and `bar s=bar t=C_rad h_n>0`.

If the selector's `eta` is identified with the B.9 slack that is sent to zero,
both safe indicators vanish, the rule is the zero fallback, and the risk is
one for every `n`. This contradicts `C_rho n^{-1/2}` for sufficiently large
`n`. The issue is therefore a substantive estimator-definedness gap, not a
typographical preference.

## Reproduction verdict

All four PI-listed gaps are present in the controlling source. The old R3
threshold record does not cure them because it is absent from the Candidate,
belongs to a different parameter/envelope field, and leaves the current
overloaded symbol unresolved.

