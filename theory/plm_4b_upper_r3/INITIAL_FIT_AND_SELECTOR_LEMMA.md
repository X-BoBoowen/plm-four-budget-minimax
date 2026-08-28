# Initial-Fit, Localized-Process, and Public-Selector Lemma

Status: `PROVED UNDER FROZEN M1`.

## Fixed event

Let `z0=8 log(en)`. For a class with reference radius `r`, set
`bar_r=C_rad(r vee h_n)`. Define `E0` as the simultaneous event containing:

1. multiplier and quadratic-process inequalities C02--C03 on every dyadic
   shell for both public difference classes and both data halves;
2. the two initial-fit bounds C04--C05 at `z0`;
3. the O oracle-denominator and R residual-denominator concentration events;
4. empirical/population norm comparison for the finitely many near-best
   comparator errors.

Then

\[
P(E_0^c)\le K_{fail}(en)^{-8}.
\tag{1}
\]

## Localized process proof with frozen constants

On a shell `2^{j-1}bar_r<||f||_2<=2^j bar_r`, conditional
symmetrization contributes factor two, contraction for `f^2` contributes at
most `4B0`, and bounded Bernstein contributes at most

\[
8B_0^2\{2^j\bar r\sqrt{(z_0+2j)/n}+(z_0+2j)/n\}.
\]

The Appendix all-radii inequality and the definition of `C_rad` bound the
expected process by `K_0 r 2^j bar_r`. Summing
`2 exp[-(z0+2j)]` over `j>=0`, and using
`2uv<=u^2/8+8v^2`, gives C02--C03 with coefficient at most
`32K_0<=K_H`. Radii below `bar_r` are embedded in the `bar_r` ball; no
rescaling of a function and hence no star-shapedness is used. The same proof
applies to a fixed approximation error by ordinary bounded Bernstein.

## Treatment initial fit

For any `epsilon>0`, choose `g_pi` in the M1 dense representation with

\[
\|g_\pi-\pi_0\|_2\le b+\epsilon.
\]

The `tau_n` basic inequality for `hat_pi`, with
`T=pi0(X)+u`, is

\[
P_{n,2}(\widehat\pi-g_\pi)^2
\le2P_{n,2}u(\widehat\pi-g_\pi)
+2P_{n,2}(\pi_0-g_\pi)(\widehat\pi-g_\pi)+\tau_n.
\]

C02--C03 and `2uv<=u^2/8+8v^2` absorb three eighths of the quadratic term.
All remaining numerical coefficients are bounded by
`64K_H B0^2(1+v_-^{-1})<=K_fit`. Letting `epsilon` decrease to zero gives

\[
\|\widehat\pi-\pi_0\|_2
\le K_{fit}(b+t+\bar t+\rho_n).
\tag{2}
\]

At the initial-fit confidence event, `sqrt(z0/n)<=bar_t` and
`sqrt(tau_n)=rho_n`.

## Joint initial fit

Use `(beta0,g_mu)` as comparator and write

\[
v=\gamma T+f(X),\qquad
\gamma=\widehat\beta_0-\beta_0,
\quad f=\widehat\mu-g_\mu.
\]

The constant conditional residual variance gives the exact curvature

\[
E v^2=E\gamma^2u^2+E\{\gamma\pi_0+f\}^2
\ge v_-\gamma^2.
\]

Also `||f||_2` is controlled by `||gamma pi0+f||_2+B0|gamma|`.
Consequently

\[
Ev^2\ge \frac{v_-}{2(1+B_0)^2}
\{\gamma^2+\|f\|_2^2\}.
\tag{3}
\]

Applying the same frozen C02--C03 bounds to the basic inequality and using
(3), with every absorption coefficient bounded by `K_fit`, yields

\[
|\widehat\beta_0-\beta_0|+\|\widehat\mu-\mu_0\|_2
\le K_{fit}(a+s+\bar s+\rho_n).
\tag{4}
\]

No minimizer attainment, convexity or first-order condition is used.

## Frozen public radii

On an O-safe cell, (2), its trivial envelope bound, and `K_d>=K_fit` give
`||hat_pi-pi0||_2<=d_pi`. On an R-safe cell, (2)--(4), their trivial envelope
bounds, and the definition of `d_all` give the registered total-error bound.

The safe rule and `eta<=min(B_pi/K_d,B_all/K_d)` imply

\[
d_\pi\ge K_d\bar s,\qquad d_{all}\ge K_d\bar t.
\tag{5}
\]

Therefore the tuning parameters are positive and

\[
\lambda_O,\lambda_R\le K_\lambda/K_d^2\le1/16.
\tag{6}
\]

Moreover `bar r>=C_rad h_n`, `d<=B_all`, and `tau_n=n^-12` imply

\[
\sqrt{\tau_n/\lambda}
\le \frac{B_{all}}{\sqrt{K_\lambda}C_{rad}}
\frac{n^{-11/2}}{\sqrt{\log(en)}}
\le K_{tol}q.
\tag{7}
\]

Thus C04--C06 and C14--C15 close with the frozen DAG.

## Selector and fallback

The estimator uses the already proved public rule `x<=y` O, `y<x` R and
the same radius fallback. These are algebraic inputs, not re-estimated from
data. Ties and safe-boundary equality are therefore measurable and unique.

