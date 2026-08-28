# K3 Definition-Drift Certificate

Status: `CERTIFIED BEFORE K3-R1 REPAIR PROOF`

Certificate time: `2026-08-23T17:40:02.4486576+08:00`

## PI controlling correction

The K3 terminal `Q1 GLOBAL EXPECTED-L1 UPPER BOUND CERTIFIED` is rejected. K3 preserved the branch programs by name but changed the public radii that decide whether those programs run. Exact branch eligibility is part of the estimator, so constant-order equivalence cannot repair this defect.

## Field-by-field comparison

| Field | O-K2/R-K1/R3 authority | K3 value | Equal? | Scientific effect |
|---|---|---|---|---|
| `h_n` | `sqrt(log(en)/n)` | same | yes | none |
| `bar_s` | `C_rad(s vee h_n)` | `s+C_rad h_n` | no | can change O safe/unsafe verdict |
| `bar_t` | `C_rad(t vee h_n)` | `t+C_rad h_n` | no | can change R safe/unsafe verdict |
| `eta` | final frozen R3 DAG node `K_eta^{-1}` | referenced as the same frozen constant | yes | defect is not an `eta` retuning |
| tie rule | `x=y` goes to O | same | yes | none |
| safe equality | `bar_s=eta` and `bar_t=eta` eligible | same inequality convention | yes syntactically, but applied to different radii | boundary set changes |
| fallback | zero when neither eligible safe branch is selected | same | yes as an action | the set receiving fallback changes |
| clipping | scalar projection to `[-3,3]` | same | yes | none |
| O predicate | `x<=y` and `C_rad(s vee h_n)<=eta` | `x<=y` and `s+C_rad h_n<=eta` | no | K3 can invoke O outside its certified cell or fail to invoke it inside |
| R predicate | `y<x` and `C_rad(t vee h_n)<=eta` | `y<x` and `t+C_rad h_n<=eta` | no | K3 can invoke R outside its certified cell or fail to invoke it inside |

## Analytic legal drift family for the frozen constants

The frozen R3 DAG has `C_rad>=16` and `eta<=1/64`; in particular `C_rad>2` and

```text
delta=eta/C_rad,
0<2delta<=1.
```

Choose the legal public budgets

```text
a=0, s=2delta, b=2delta, t=0.
```

Then `x=y=2delta`, so the frozen tie rule selects the O side. Since `h_n -> 0`, choose an integer `n` so large that

```text
h_n <= eta(C_rad-2)/C_rad^2.
```

For the K3 additive radius,

```text
bar_s_K3
=s+C_rad h_n
<=2eta/C_rad+eta(C_rad-2)/C_rad
=eta.
```

K3 therefore declares this point O-safe and runs O. For the authoritative max radius, `s>=h_n` and

```text
bar_s_star=C_rad(s vee h_n)=C_rad s=2eta>eta.
```

The authority therefore declares the same public tuple O-unsafe and returns zero. This is an exact eligibility contradiction, not a rate comparison. A mirror construction gives the analogous R-side drift.

## Reclassification consequence

- Original K3 files remain byte-preserved historical evidence.
- Original K3 Terminal A is rejected/superseded and cannot control scientific state.
- O-K2 and R-K1 remain valid because their own estimators and safe predicates are unchanged.
- Global-upper certificate count returns to zero until the K3-R1 terminal is selected.
- Formal progress remains `85%`.

