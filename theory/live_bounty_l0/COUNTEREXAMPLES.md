# Counterexamples and boundary cases

## C1 — large cardinality is not private hardness

For point functions on `N` points, `VC=1` and `|C|=N`, but known approximate-
private learners use sample complexity independent of `log N` up to the standard
parameters. Thus `log|C| >> VC` alone is not a hardness certificate.

## C2 — thresholds do not reach the requested scale

Finite thresholds have `VC=1` and `|C|=N+1`, but their approximate-private
sample complexity is iterated-logarithmic, not `Omega(log N)`. This is a known
source baseline, not a new counterexample.

## C3 — direct-product cardinality amplification fails

Take `C_{k,N}` with `N=2^(2^k)`. Then `VC=k` and
`log|C|=Theta(k2^k)`, satisfying a strong cardinality/VC gap. Nevertheless the
product-threshold knockout lemma supplies a private upper polynomial in `k` up
to iterated/ordinary logarithms. Hence product cardinality does not amplify the
threshold lower bound to the source scale.

## Boundary checks

- `k=1`: the theorem reduces to the standard finite-threshold class.
- `N=1`: the class is the full binary class on `k` public blocks, with
  cardinality `2^k` and VC `k`; no super-VC gap is present.
- two points in one block: trace `(1,0)` is impossible, certifying the VC upper.
- one point per block: all binary traces occur, certifying the VC lower.
- a block of probability below `alpha/(2k)`: arbitrary prediction is permitted,
  but the sum of all such masses is at most `alpha/2`.
- a block exactly at the heavy threshold: the Chernoff calculation uses a weak
  `>=` and remains valid.

All claims above are proofs or consequences of cited theorems; finite enumeration
is only a sanity check.

