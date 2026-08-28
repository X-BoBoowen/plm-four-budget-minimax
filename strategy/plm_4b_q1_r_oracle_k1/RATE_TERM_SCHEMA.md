# Frozen R Rate-Term Schema

Freeze time: `2026-08-23T16:01:10.4221545+08:00`.

Write `r=bar t`, `d=d_all`, `w_z=sqrt(z/n)`, and
`ell=sqrt(tau_n/lambda_R)`.  Every proof term must use exactly one ID below.

## Deterministic terms

| ID | Term | Intended destination |
|---|---|---|
| D01 | `b d` | `bx+y^2+q` |
| D02 | `y^2` | `y^2` |
| D03 | `r^2` | `y^2+q` |
| D04 | `lambda_R d^2` | `r^2` |
| D05 | `tau_n` and `ell(b+r)` | `q` |
| D06 | clipped fixed failure/endpoint contribution | `q` |

## Confidence-dependent terms

| ID | Term | Source to retain |
|---|---|---|
| Z01 | `w_z` | efficient influence/noise |
| Z02 | `(b+d+y+r)w_z` | fitted errors and conditional noise |
| Z03 | `(b d/r)w_z` | fixed-comparator times edit amplification |
| Z04 | `w_z^2` | Bernstein/quadratic terms |
| Z05 | `(d/r)w_z^2` | edit amplification times treatment noise |
| Z06 | `w_z^3` | denominator perturbation times influence |
| Z07 | `ell w_z` | approximate-minimizer tolerance |

The frozen candidate tail skeleton is

`R0=D01+D02+D03+D04+D05`,

`Rz=Z01+...+Z07`.

This schema is not a theorem.  A missing term must be added by append-only
amendment and carried to the terminal; it may not be silently dominated
before being recorded.  Empirical, population and conditional empirical
norms must remain typed in the numerator ledger.
