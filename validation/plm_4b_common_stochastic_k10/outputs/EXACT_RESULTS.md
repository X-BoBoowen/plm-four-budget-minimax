# K10 Exact and Heuristic Output Summary

## Exact rational outputs

At `B0=3`, `v_-=1`, `s=t=1`, `n=16`:

- `K0=2058307510316993/93389491818759979008`;
- `K1=1/65537`;
- both are below their frozen `w^2/9` and `w^2/256` bounds;
- forward G1 and independent raw-mass G2 agree exactly.

At the nonparametric boundary `B0=3`, `v_-=1`, `w=1/2`, `n=16`, the stored
label-0 log-chi-square upper is

`-382514471717298147770623/747098834859248320512 < -511`.

The hostile central public-dictionary attack has the deliberately looser exact
log upper `-18400/9`.

## Certified logical outputs

- all unmutated raw laws normalize and have strictly positive atoms;
- treatment residual variance is exactly `v_-` under both labels;
- PLM conditional means, envelopes, common reference, target identity, public
  class pair and coordinate pairing pass;
- corrupted `Delta` fails common reference;
- label-specific class metadata fails public-information audit;
- broken coordinate pairing fails the Gram interface.

## Floating-point/heuristic column

Converting `exp((-18400/9)/2)` to binary64 underflows and prints `0.0`.  The
true upper is strictly positive; only the analytic inequality `<1/4` is used.
The reduced eight-coordinate maximum-correlation scan is marked
`NONCERTIFYING_REDUCED_DICTIONARY` and is never used as proof.
