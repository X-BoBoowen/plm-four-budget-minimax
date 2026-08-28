# TILTERR-K0 definitions and source reconstruction

## Evidence status

Everything labelled `EXACT PROOF` below was re-derived after the protocol
freeze.  Source statements are labelled `SOURCE THEOREM`; they are not new
results.  No statement in this file receives novelty, Idea, or Program credit.

## Source-native setting

Let `p` be a Borel probability measure on `R^d` with
`supp(p) subset B_2(C)`.  For `v in R^d`, write

`Z_v = E_p exp(<v,X_0>)` and `q_v(dx)=exp(<v,x>)p(dx)/Z_v`.

For `sigma in (0,1)`, set

`t=t_sigma=sqrt(1-sigma^2)` and `a=a_sigma=sigma^2/t`.

For any clean law `mu`, `mu_sigma` is the law of
`t X_0+sigma G`, where `X_0~mu`, `G~N(0,I_d)`, independently.  Its score is
`s_sigma^mu=grad log mu_sigma`.  Gaussian convolution gives a positive smooth
density on all of `R^d` for every `sigma>0`.

## Controlling-source reconstruction

The official Moitra--Risteski--Rohatgi full text states:

- `SOURCE ASSUMPTION 2.2`: `C_norm>=1` and the clean base support is contained
  in `B_2(C_norm)`.
- `SOURCE ASSUMPTION 2.3`: exact query access to `grad log p_sigma(x)` for all
  `x` and every `sigma in (0,1)`.  The paper explicitly identifies learned
  score error as an open issue.
- `SOURCE THEOREM 2.4`: for a bounded-support target and exact score queries,
  `UnadjustedSampler` runs in `poly(d,epsilon^{-1},C_norm)` time and returns a
  projected law within `epsilon` in `W_2`.
- `SOURCE ALGORITHM 1`: for a linear tilt, the supplied target score is

  `s_star_sigma(x)=v/t+s_sigma^p(x+a v)`.

- `SOURCE THEOREM 3.2`: Algorithm 1 plus Theorem 2.4 samples the linear tilt in
  polynomial time with `W_2` error at most `epsilon` under exact scores.
- `SOURCE LEMMA 3.3`: the score identity is

  `s_sigma^{q_v}(x)=v/t+s_sigma^p(x+a v)`.

The conclusion explains why approximate scores are nontrivial: training error
is small on average under base forward marginals, while tilted sampling may
query substantially different trajectories.

## Frozen-formula discrepancy

The result-blind protocol faithfully froze the PI prompt's displayed formula

`s_sigma^{q_v}(x)=t v+s_sigma^p(x+a v)`.

That formula is not Algorithm 1 or Lemma 3.3.  The source has `v/t`, not
`t v`.  Since

`v/t-t v=(1/t-t)v=(sigma^2/t)v=a v`,

the discrepancy is nonzero whenever `sigma>0` and `v!=0`.  It is independently
verified in `ERROR_TRANSFER_IDENTITY.md`.  This is a target-falsification
finding, not an amendment and not a silent theorem repair.

## Approximate-score objects

Let `hat s_sigma^p=s_sigma^p+e_sigma` for a measurable vector field.  Distinguish:

- the source-correct transform
  `hat s_correct=v/t+hat s_sigma^p(x+a v)`;
- the frozen prompt transform
  `hat s_frozen=t v+hat s_sigma^p(x+a v)`.

Only the second is the frozen target.  The first is analyzed solely to diagnose
the mathematical object and receives zero allocation credit.

## Endpoint conventions

The frozen theorem has `sigma in (0,1)`.  Statements at `sigma=0` are limits or
separate endpoint checks.  As `sigma downarrow 0`, `t->1` and `a->0`.  As
`sigma uparrow 1`, `t->0` and both `v/t` and `a v` may diverge.  There is no
claim at `sigma=1`.

