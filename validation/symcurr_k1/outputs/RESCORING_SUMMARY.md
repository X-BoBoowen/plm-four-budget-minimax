# Frozen K0 candidate rescoring

**Evidence:** `HEURISTIC`, except for the separately isolated candidate in
`INTERVAL_CERTIFICATE.md`.

The rerun used exactly the 120 nonconstant label triples over
`{-2,-1,0,1,2}`, four frozen rational learning rates, `ABC/ACB`, 27 K0 central
seeds from `{-1,0,1}^3`, and one/two epochs.  No grammar item was added.

| Period | Newton starts | converged hits | strict positive-risk | tangent stable | quotient stable | joint | joint unique roots | max unit residual |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| one epoch | 25,920 | 16,424 | 4,286 | 336 | 382 | 320 | 172 | `9.894e-12` |
| two epochs | 25,920 | 16,496 | 4,856 | 524 | 566 | 522 | 198 | `9.924e-12` |

Across the 366 distinct joint roots, 362 use an all-active fixed branch and
four use a mixed itinerary.  These counts are candidate-allocation diagnostics,
not existence or completeness theorems.

## Selected mixed-itinerary record

- labels: `(-1,2,1)` on inputs `(-1,0,1)`;
- `eta=1/4`, curriculum `ACB=(0,2,1)`, two epochs;
- symmetric base point (floating recovery only):
  `(0.6194635980144476, 0.6208107631533589, 0.6832382778030779)`;
- itinerary: `111011`;
- cycle residual: `1.11e-16` (floating diagnostic);
- minimum absolute gate margin: `0.062427514649719`;
- empirical risk: `0.4783768568897353`;
- tangent spectral radius: `0.7083795209999366`;
- full transverse spectral radius: `1` because of the transported unit mode;
- quotient spectral radius: `0.961936570622746`;
- unit residual: `1.11e-16`;
- normal-to-tangent coupling in the chosen quotient basis:
  approximately `(0.29859,-0.01513)`.

Only the interval/Krawczyk upgrade may be used as proof.  The complete search
non-hit for the desired paired native lift remains
`SEARCH NON-HIT — ZERO EVIDENCE`.

