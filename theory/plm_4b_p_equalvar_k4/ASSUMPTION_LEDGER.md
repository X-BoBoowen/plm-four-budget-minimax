# K4 Assumption Ledger

## Frozen assumptions used

- `B0>=3`, `|T|,|u|,|pi|,|Y|,|beta|,|mu|,|epsilon|<=B0`;
- `E[u|X]=0`, `E[u^2|X]=v in [v_-,v_+]` with distribution-specific constant `v`;
- `E[epsilon|X,T]=0`;
- Q1 order `sup_Gamma inf_delta_Gamma sup_P`;
- public M1 representation and four budgets in `[0,1]^4`;
- expected absolute loss and `2n` iid observations.

## Changes

```text
new assumptions = 0
removed assumptions = 0
support changes = 0
variance relaxations = 0
label-dependent variances = 0
budget retunings = 0
source lower imports = 0
manuscript changes = 0
```

The exact boundary tuple is already admitted by the frozen declaration `0<v_-<=v_+<infinity`; it is not an added adversarial condition. Excluding it by requiring variance/support slack would be a stronger theorem assumption and is not adopted in K4.

The empty-tuple condition `v_-<=B0^2` is necessary for nontrivial scope, but it is not sufficient for the P lower. At minimum, any future theorem would need to exclude equality or otherwise decouple the residual/treatment envelopes; K4 does not assert that strict inequality alone suffices for the full fuzzy divergence.

