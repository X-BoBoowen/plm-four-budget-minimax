# Falsifier and Boundary Audit

Finite checks below are diagnostics only. The affirmative evidence is the
continuous derivation in the DAG, empirical repair, selector proof, and O/R
replay.

## Hostile attacks

| Attack | Construction | Result |
|---|---|---|
| old all-zero-budget interpretation | singleton classes, `beta=1`, `T=Y=+-sqrt(v_-)`, selector slack sent to zero | certified counterexample to the current overloaded-`eta` text; motivates repair |
| `K_d=8` insufficient | force active, inactive, and equality caps under `r<=B_pi/8` | no failure: both minimum arguments are at least `8r`, hence `lambda<=1/64`; outside the safe threshold the inequality can fail, but that cell is fallback |
| `C_rad` cycle | trace joint radius, process constants, tuning, and downstream oracle constants | no cycle in the repaired DAG; old generic maximum prose is rejected |
| empirical event non-uniform | truth error is not a difference-class element; comparator infimum may be unattained | direct substitution is invalid; repaired split uses a uniform countable event plus a deterministic comparator and tail-event limit |
| cap boundary | `B_pi=8 bar s` or `B_all=8 bar t` | both active- and inactive-case bounds agree; `d=8r`, `lambda=1/64` |
| zero treatment vector | extremal law with `T=0` off a `p` mass and `|T|=B_0` on it | (S.2)--(S.3) certify probability and expected-risk absorption |
| raw/clipped mismatch | raw values inside and far outside `[-3,3]` | projection is nonexpansive relative to every legal target; branchwise and final clipping agree because indicators are exclusive |
| hidden learner information | inspect every new node and branch | all estimator nodes use only `rho,n,budgets,Gamma,data`; comparators and good events remain proof-only |
| `n=1`/zero budgets | `h_1=q=1`, `bar s,bar t>0` | branch tunings remain defined; empty concentration windows are handled by clipped loss and `q=1` |
| safe and orientation equalities | `x=y`, `bar r=vartheta_rho` | tie belongs to O and weak safe inequality includes equality; cells remain exhaustive |

## Exact finite diagnostic

The script
`validation/plm_4b_upper_selector_validation_k1/exact_boundary_checks.py`
uses Python `Fraction` arithmetic for cap, selector, fallback, clipping, and
the old counterexample checks. It tested:

- 512 rational cap points: active 314, inactive 186, equality 12;
- 1,296 rational selector cells;
- 1,344 strict fallback cells;
- 30 clipping/target pairs;
- 20 zero-treatment probability diagnostics;
- one exact old all-zero-budget counterexample.

Result: `failures=0`.

The system `python` alias first failed because no default interpreter was
configured. The identical script then ran with the bundled workspace Python.
The tool failure is recorded as an environment event and has no mathematical
interpretation.

## Strongest surviving vulnerability

The narrowest point is the zero-slack empirical comparator passage. A claim
that infinitely many comparator-specific events were merged into one finite
event would be false. The repaired proof avoids it by deriving a scalar tail
inequality for every positive slack and using continuity of tail events.
After this correction, no counterexample requiring a smaller theorem field
was found.

## Falsifier verdict

The old Candidate wording is falsified. The proposed repair, with the corrected
event-limit formulation and explicit constant DAG, survives all registered
attacks. Numerical non-hits are not used as proof.

