# K3-R1 Drift Scope

Status: `FROZEN`

## Corrected fields

Only the two public radii and the predicates containing them are corrected:

```text
bar_s: s+C_rad h_n       -> C_rad(s vee h_n),
bar_t: t+C_rad h_n       -> C_rad(t vee h_n).
```

## Preserved fields

`h_n`, `eta`, `x`, `y`, tie rule, safe equality, O estimator, R estimator, sample split, all branch constants, tolerances, objective definitions, denominator floors, zero fallback, clipping, loss, `q`, `X`, `T_mu`, `T_pi`, `W`, M1 interface, and Q1 quantifier order are preserved.

## Scientific reclassification

- Original K3 Terminal A: `REJECTED / SUPERSEDED — NONCONTROLLING HISTORICAL RECORD`.
- Original K3 files: byte-preserved; no overwrite or amendment.
- O-K2 and R-K1 terminals: remain valid.
- Global upper before the K3-R1 terminal: uncertified, count `0`.
- Formal progress: `85%`.

This phase may re-certify only the corrected max-radius upper. It cannot rehabilitate the additive estimator or create lower/paper credit.

