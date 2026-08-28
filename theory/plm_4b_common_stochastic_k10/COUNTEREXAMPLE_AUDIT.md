# Counterexample and Hostile-Falsifier Audit

## Independent reconstruction

`falsifier_raw_laws.py` shares no implementation with the forward exact
checker.  It reconstructs treatment conditionals, response conditionals and
all six `(T,R)` atoms, then audits normalization, strict positivity, exact
variance, PLM means, envelopes, the common reference, target scale, public
classes and coordinate pairing.

Exact rational fixtures covered:

| Scenario | Branch/result |
|---|---|
| `s=0`, `t=0`, or both | zero-target branch passes |
| `s=t=1`, `n=16` | nonparametric boundary passes |
| `s=1/8<<t`, `t=1/8<<s` with `n=4096` | both nonparametric imbalances pass |
| `n=1,15` | native-`q` small-sample branch |
| `n=16` | exact transition to nonparametric branch at unit budgets |
| `v_-=10^-6`, `B0=3` | legal near-zero strict interior |
| `v_-=(2999/1000)^2`, `B0=3` | legal near-saturation strict interior |

## Deliberate corruptions

- Multiplying `Delta` by two makes the atomwise references unequal and also
  breaks the target identity; first failure: `common_reference`.
- Making the public class label-dependent leaves the raw laws intact but
  fails the information interface; first failure: `public_classes`.
- Breaking the shared Walsh-coordinate pairing fails the Gram construction;
  first failure: `coordinate_pairing`.

Thus the checker is not a tautological transcription that accepts every
nearby family.

## Public-dictionary estimator attack

The strongest natural attack is to scan every public Walsh coordinate and
sign and select the maximum-likelihood label/index.  The exact analytic
mixture bound covers this rule and all other Borel estimators; at the central
fixture its stored rational log-chi-square upper is `-18400/9`.  A binary64
conversion of the derived TV upper underflows to `0.0`; this is explicitly a
floating-point artifact, not an assertion that TV equals zero.

A reduced eight-coordinate maximum-correlation attack is catalogued as
`NONCERTIFYING_REDUCED_DICTIONARY`.  Its success or failure is not used as
proof.  No counterexample satisfying every native constraint was found, but
that non-hit likewise carries no theorem weight.
