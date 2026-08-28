# Radius-Fallback Partition

## Constants

The frozen constants are

\[
C_0=4,\qquad\eta=1/64,\qquad
\delta=\eta/C_0=1/256,
\]

\[
h_n=\sqrt{\log(en)/n},\qquad q=n^{-1/2}.
\]

The zero fallback has loss at most three because `|beta0|<=3`.

## Log-threshold case

For every integer `n>=1`,

\[
\log(en)\le2\sqrt n.
\tag{1}
\]

Indeed `2sqrt(n)-1-log(n)` vanishes positively at no point: its derivative is
`n^-1/2-n^-1`, nonnegative for `n>=1`, and its value at one is one. Hence

\[
h_n^2\le2q.
\]

If `h_n>delta`, then `q>delta^2/2`, so

\[
3\le6\delta^{-2}q\le6\delta^{-2}L_\star.
\]

This handles every small-`n` or log-floor-triggered fallback.

## O-selected radius failure

Suppose `x<=y` and `bar_s=4(s vee h_n)>eta`. If the preceding log case does
not hold, then `s>delta`.

- If `t>=s/2`, then
  \[
  M=(s\wedge t)^2\ge s^2/4>\delta^2/4.
  \]
- If `t<s/2`, then `b+t=y>=x>=s`, so `b>s/2`. Therefore
  \[
  P=s(b\wedge s)\ge s^2/2>\delta^2/2.
  \]

In both subcases `L_star>=delta^2/4`, and the fallback risk is at most
`12 delta^-2 L_star`.

## R-selected radius failure

Suppose `y<x` and `bar_t=4(t vee h_n)>eta`. Outside the log case, `t>delta`.

- If `s>=t/2`, then
  \[
  M=(s\wedge t)^2\ge t^2/4>\delta^2/4.
  \]
- If `s<t/2`, then `a+s=x>y>=t`, so `a>t/2`. Hence
  \[
  O=t(a\wedge t)\ge t^2/2>\delta^2/2.
  \]

Again `L_star>=delta^2/4`.

## Exhaustion

Exactly one of `x<=y` and `y<x` holds. In its selected branch, exactly one of
the safe-radius condition and its failure holds. Thus the safe O cell, safe R
cell, and the two fallback cells are finite, mutually exclusive, and
exhaustive.

## Verdict

`FALLBACK GATE PASSES WITH AN EXPLICIT UNIVERSAL CONSTANT`.

