# Global Algebraic Equivalence

## Theorem

For every `(a,s,b,t) in [0,1]^4`, define

\[
X=AB+M+t(a\wedge t)+s(b\wedge s),
\qquad
V=\min\{A,D,T_\mu,T_\pi\}.
\]

Then

\[
\boxed{\frac15 X\le V\le 6X.}
\]

Thus Gate 1 passes globally. The constants are not optimized.

## Lower comparison: every upper candidate dominates `X/5`

Write `O=t(a wedge t)` and `P=s(b wedge s)`.

### Candidate `A`

Because `B=b+t^2<=2`, `AB<=2A`. Also

\[
M\le s^2\le A,\qquad O\le a\le A,\qquad P\le s^2\le A.
\]

Hence `X<=5A`.

### Candidate `D`

Since `A<=a+s` and `B<=b+t`, `AB<=D`. Furthermore

\[
M\le st\le D,\quad O\le at\le D,\quad P\le sb\le D.
\]

Hence `X<=4D`.

### Candidate `T_mu`

Expanding `AB` gives

\[
AB=ab+at^2+s^2b+s^2t^2
\le a(b+t)+2s^2\le2T_\mu.
\]

Moreover `M<=s^2`, `O<=at`, and `P<=s^2`, all bounded by `T_mu`.
Therefore `X<=5T_mu`.

### Candidate `T_pi`

Similarly,

\[
AB\le b(a+s)+2t^2\le2T_\pi,
\]

while `M<=t^2`, `O<=t^2`, and `P<=bs`, all bounded by `T_pi`.
Thus `X<=5T_pi`.

Taking the minimum proves `V>=X/5`. These inequalities remain valid when
one or more budgets are zero; when `X=0`, they also force `V=0`.

## Upper comparison: six exhaustive dominance regimes

It suffices in each regime to exhibit one candidate bounded by `6X`.
Throughout, `ab<=AB`, `O=t(a wedge t)`, and `P=s(b wedge s)`.

### Regime 1: `a>=t` and `b<=s`

Choose `T_pi`. Here `O=t^2`, `P=bs`, `b^2<=bs`, and `bt<=ab`.
Consequently

\[
T_\pi=ab+bs+b^2+2bt+t^2
\le3AB+2P+O\le6X.
\]

### Regime 2: `a<=t` and `b>=s`

Choose `T_mu`. Here `O=at`, `P=s^2`, `a^2<=at`, and `as<=ab`.
Thus

\[
T_\mu=ab+at+a^2+2as+s^2
\le3AB+2O+P\le6X.
\]

### Regime 3: `a>=t`, `b>=s`, and `a>=b`

Choose `T_pi`. Since `s<=b<=a` and `t<=a`,

\[
bs\le ab,\quad b^2\le ab,\quad bt\le ab,
\]

and `O=t^2`. Therefore `T_pi<=5AB+O<=6X`.

### Regime 4: `a>=t`, `b>=s`, and `a<=b`

Choose `T_mu`. Since `t<=a<=b` and `s<=b`,

\[
at\le ab,\quad a^2\le ab,\quad as\le ab,
\]

and `P=s^2`. Therefore `T_mu<=5AB+P<=6X`.

### Regime 5: `a<=t`, `b<=s`, and `s<=t`

Choose `T_mu`. We have `a^2<=at=O`, `as<=at=O`, and
`s^2=M`. Hence

\[
T_\mu\le AB+4O+M\le6X.
\]

### Regime 6: `a<=t`, `b<=s`, and `t<=s`

Choose `T_pi`. We have `b^2<=bs=P`, `bt<=bs=P`, and
`t^2=M`. Hence

\[
T_\pi\le AB+4P+M\le6X.
\]

The regimes cover every point; ties may be assigned to either adjacent case.
This proves `V<=6X`.

## Parametric term

Adding the same nonnegative `q` preserves universal equivalence. Indeed,

\[
\frac15(q+X)\le q+V\le6(q+X).
\]

No parametric term is used to conceal a nonparametric counterexample.

## Exact-check disposition

The separately registered rational checker reproduced the hand-derived zero,
P1, mirror, and G14 fixtures and scanned denominator-16 points. Its observed
ratio range was `[1/4,32/21]`. This is only a transcription/falsification
check; the theorem above is the complete evidence.

## Gate verdict

`GATE 1 PASS — GLOBAL PURE-ALGEBRA EQUIVALENCE CERTIFIED`.

