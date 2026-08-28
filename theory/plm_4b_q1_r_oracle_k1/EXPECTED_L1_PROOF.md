# Expected-L1 Proof for the Frozen R Branch

Let `L=|hat beta_R-beta0|`.  Because `beta0 in [-3,3]` and the reported
estimate is clipped to this interval, `0<=L<=6`.

For `n` above the fixed small-sample threshold, the all-z theorem gives, for
`1<=z<=cn`,

`Pr{L>K(R0+F(z))}<=K exp(-z)`,

where

`F(z)=A_1 sqrt(z/n)+A_2 z/n+(z/n)^{3/2}+ell sqrt(z/n)`,

`A_1=1+b+d+y+r+bd/r`, `A_2=1+d/r`.

Apply layer cake to the monotone threshold.  The interval below `z=1`
contributes `K(R0+F(1))`; the change of variables on `[1,cn]` gives the same
gamma integrals as on `[0,infinity)` up to a fixed constant; and the endpoint
event plus clipping contributes `6K exp(-cn)`.  Explicitly,

`E L <=K R0
 +K A_1 Gamma(3/2)/sqrt n
 +K A_2 Gamma(2)/n
 +K Gamma(5/2)/n^(3/2)
 +K ell Gamma(3/2)/sqrt n
 +6K exp(-cn)`.                                                     (E1)

No fixed-confidence event is substituted for this family.  Events may vary
with `z`, exactly as allowed by layer cake.

`RATE_ABSORPTION_PROOF.md` proves separately that every term in (E1),
including

`bd/(r sqrt n)` and `d/(nr)`,

is at most `C(q+bx+y^2)`.  The endpoint exponential is at most `Cq` after a
fixed enlargement.  For the finitely many small `n`, including `n=1`, the
clipped bound `L<=6<=Cq` applies directly.  Therefore

`E_P|hat beta_R-beta(P)|<=C{q+bx+y^2}`.                              (E2)

All constants depend only on the frozen regularity tuple.  Since the proof
was for an arbitrary fixed legal pair and law with uniform constants, taking
the two prescribed suprema proves the frozen R-safe Q1 target.

This is U20 and U21 for the R branch only.  It does not establish U23, an O
oracle, the global selected upper, any lower bound, or a characterization.
