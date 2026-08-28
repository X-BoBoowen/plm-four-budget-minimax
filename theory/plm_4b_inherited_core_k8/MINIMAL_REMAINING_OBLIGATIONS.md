# Minimal Remaining Strict-Interior Lower Obligations

Status: `PROVED ALGEBRAIC REDUCTION — NOT A LOWER-BOUND CERTIFICATE`.

Let `a,s,b,t in [0,1]` and define

\[
A=a+s^2,\qquad B=b+t^2,\qquad M=(s\wedge t)^2,
\]
\[
O=t(a\wedge t),\qquad P=s(b\wedge s).
\]

## 1. The `at^2` term

There are two exhaustive cases.

- If `a<=t`, then `O=ta` and, because `t<=1`,
  \[
  at^2\le at=O.
  \]
- If `t<a`, then `O=t^2` and, because `a<=1`,
  \[
  at^2\le t^2=O.
  \]

Therefore `at^2<=O` on the full budget cube, including equality and zero
boundaries.

## 2. The `bs^2` term

Again split exhaustively.

- If `b<=s`, then `P=sb` and `s<=1` gives
  \[
  bs^2\le bs=P.
  \]
- If `s<b`, then `P=s^2` and `b<=1` gives
  \[
  bs^2\le s^2=P.
  \]

Thus `bs^2<=P` everywhere.

## 3. The `s^2t^2` term

If `s<=t`, then `M=s^2` and
\[
s^2t^2\le s^2=M
\]
because `t<=1`. If `t<s`, then `M=t^2` and
\[
s^2t^2\le t^2=M
\]
because `s<=1`. Hence `s^2t^2<=M` everywhere.

## 4. Product expansion and domination

Exact expansion gives
\[
AB=(a+s^2)(b+t^2)=ab+at^2+bs^2+s^2t^2.
\]
The three proved inequalities imply
\[
AB\le ab+O+P+M. \tag{1}
\]

Set
\[
X=AB+M+O+P,\qquad Y=ab+M+O+P.
\]
Because `AB>=ab`,
\[
Y\le X. \tag{2}
\]
By (1),
\[
X\le ab+2(M+O+P)=Y+(M+O+P)\le 2Y, \tag{3}
\]
where the final inequality uses `M+O+P<=Y`.

Consequently the explicit, uniform two-sided comparison is
\[
\boxed{\;ab+M+O+P\le AB+M+O+P\le2(ab+M+O+P)\;}.
\]
The constants are exactly `1` and `2`, independent of all budgets and of the
strict-interior regularity tuple.

## 5. Decision-changing consequence

K6 already certifies the native `q=n^{-1/2}` component and P; K7 certifies O.
Therefore `at^2`, `bs^2`, and `s^2t^2` are not independent remaining lower
obligations. Up to the displayed factor two, the only still-uncertified
strict-interior components are exactly
\[
R_{n,\rho}^{\rm pair}\gtrsim_\rho ab
\quad\text{and}\quad
R_{n,\rho}^{\rm pair}\gtrsim_\rho (s\wedge t)^2.
\]

This is an obligation reduction only. It proves neither remaining lower and
does not assemble a full characterization.

