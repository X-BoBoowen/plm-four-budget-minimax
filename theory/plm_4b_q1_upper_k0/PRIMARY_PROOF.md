# Primary Proof

## 1. D2 initial fits

Apply (M1) and (Q1) from `MULTIPLIER_AND_PRODUCT_CLASS_AUDIT.md` to the
treatment basic inequality with `h=hat pi-g_pi`.  The three terms are I01--I03.
The population comparator term is at most `(b+eps)||h||2`; Young's inequality
absorbs a fixed fraction of `||h||2^2`.  Thus, on `E_z`,

`||hat pi-pi0||2<=K{b+t+bar t+sqrt(z/n)+sqrt(tau_n)}`.  (1)

For the joint fit, apply the same lemma to I04--I06.  The exact curvature

`P(gamma T+h)^2=v gamma^2+||gamma pi0+h||2^2
 >=c0(gamma^2+||h||2^2)`

absorbs the localized linear terms.  Hence

`|hat beta0-beta0|+||hat mu-mu0||2
 <=K{a+s+bar s+sqrt(z/n)+sqrt(tau_n)}`.  (2)

No exact minimizer or random oracle witness is used.  The deterministic M1
near-best comparator slack is sent to zero after the inequalities.

## 2. D2 and D1 two-sample processes

Since `xi=Y-m0(X)` is bounded and `E[xi|X]=0`, (M1) gives, uniformly in H,

`|P2(xi f)|<=K{delta_z||f||2+delta_z^2}`.  (3)

The same lemma with fixed multiplier `m0` gives on each half

`|(P_l-P)(m0f)|<=K{delta_z||f||2+delta_z^2}`, `l=1,2`.  (4)

Together with the quadratic inequality

`|(P1-P)f^2|<=K{delta_z||f||2+delta_z^2}`,  (5)

(3)--(4) yield for `A(f)=P2(Yf)-P1(m0f)`

`|A(f)|<=K{delta_z||f||2+delta_z^2}`.  (6)

## 3. Comparator objective

By (5), `P1f^2>=||f||2^2-K{delta_z||f||2+delta_z^2}`.  Insert this and (6)
into the definition of `H_pi(m0)`.  Maximizing
`K delta_z r-r^2` over `r>=0` gives

`H_pi(m0(X_1:n))<=K delta_z^2`.  (7)

At `z=n bar t^2`, `delta_z=2bar t`, so (7) is U15.

## 4. Initial vector and objective comparison

Expand

`tilde m-m0=(hat beta0-beta0)hat pi
 +beta0(hat pi-pi0)+(hat mu-mu0)`.

The envelopes and (1)--(2) bound its population norm by `K(d_all+sqrt(z/n))`.
Conditional single-function square concentration on D1 X gives

`||tilde m-m0||n<=K(d_all+delta_z)`.  (8)

Because `0 in H`, `H_pi(m)>=0`.  The approximate objective inequality is

`lambda||hat m-tilde m||n^2+H_pi(hat m)
 <=lambda||m0-tilde m||n^2+H_pi(m0)+tau`.  (9)

Equations (7)--(9) give

`H_pi(hat m)<=K{delta_z^2+lambda(d_all+delta_z)^2+tau}`,  (10)

and, by the triangle inequality,

`||hat m-m0||n<=K{d_all+delta_z+delta_z/sqrt(lambda)
 +sqrt(tau/lambda)}`.  (11)

The `delta_z/sqrt(lambda)` term is not suppressed.

## 5. Calibration and random fitted index

For every represented `f in H`, the deterministic identity

`P1((m0-hat m)f)
 =[P2(Yf)-P1(hat m f)]-[P2(Yf)-P1(m0f)]`

and the objective definition imply

`|P1((m0-hat m)f)|<=P1f^2+H_pi(hat m)+|A(f)|`.  (12)

Use (5), (6), (10), and Young's inequality to obtain

`|P1((m0-hat m)f)|
 <=K{||f||2^2+delta_z^2+lambda(d_all+delta_z)^2+tau}`.  (13)

Both sides of (13) are controlled uniformly before any fitted substitution.
M1 makes `hat pi` an enumerated member of `G_pi`; a represented deterministic
near-best `g_pi` therefore gives `hat pi-g_pi in H`.  Substitution in (13) is
legal and proves U17.

## 6. Boundaries and tail term

The proof starts peeling at `delta_z`, so radii below `t` use set inclusion.
When `t=0`, `bar t=C_rad h_n>0`; when `b=0`, the comparator is approached by
represented elements and its slack is sent to zero.  No budget is divided by.
For `n=1` the envelope bound absorbs `delta_z>=1`; the range endpoint
`z=cn` is handled by the same Bernstein inequality.

Since `lambda=K_lambda(bar t/d_all)^2`,

`delta_z/sqrt(lambda)
 <=K d_all{1+sqrt(z/n)/bar t}`.  (14)

Also

`sqrt(tau_n/lambda)
 <=K d_all n^{-6}/bar t
 <=K n^{-11/2}/sqrt(log(en))<=Kq`,  (15)

using the frozen cap on `d_all` and `bar t>=C_rad h_n`.  Thus approximate
minimization creates no deterministic remainder beyond the existing
parametric term.

When (14) is multiplied by a conditional `sqrt(z/n)` noise factor, integration
produces `O(d_all/sqrt n+d_all/(n bar t))=O(q)` because
`bar t>=C_rad sqrt(log(en)/n)` and `d_all` is uniformly bounded.  When
multiplied by the fixed approximation `b`, the variable contribution is
`b d_all sqrt(z/n)/bar t`; on an R cell `b<=y<x` and
`d_all<=K(x+y+bar t)` unless its fixed cap is active, so its integrated value
is bounded by `K(bx+y^2+q)`.  Thus the explicit tail adds no new deterministic
rate.

Equations (3)--(15), on the common event constructed separately for each
`z`, prove the frozen target without a joint-product assumption.
