# Frozen component inventory

This inventory records the Candidate-C5 mechanisms before K0 construction.

| Component | Large-branch trigger | Original public outcome class | Original public propensity class | Hard truth location | Gap order | Small-branch splice |
|---|---|---|---|---|---|---|
| q | all `n` | `{0}` | `{0}` | both nuisances zero; scalar beta perturbation | `q` | none |
| P | `n>=16`, `s^2>=q`, `s(b∧s)>0` | finite signed two-amplitude Walsh dictionary | `{0}` | outcome in class; propensity off class | `s(b∧s)` | q when `s^2<q` or `n<16`; zero term on `s=0` or `b=0` |
| O | `n>=16`, `t^2>=q`, `t(a∧t)>0` | `{0}` | finite signed Walsh dictionary | outcome off class; propensity in class | `t(a∧t)` | q when `t^2<q` or `n<16`; zero term on `t=0` or `a=0` |
| ab | `n>=16`, `a^2+b^2>=q`, `ab>0` | `{0}` | `{0}` | both truths off class | `ab` | q when `a^2+b^2<q` or `n<16`; zero term on `ab=0` |
| M | `n>=16`, `(s∧t)^2>=q`, `s∧t>0` | zero plus signed Walsh dictionary | signed Walsh dictionary | both truths in class | `(s∧t)^2` | q when `(s∧t)^2<q` or `n<16`; zero term on `s∧t=0` |

Locked native objects:

- total sample size `N=2n`, `q=n^{-1/2}`;
- the exact three-point treatment channel with variance `v_-=v0`;
- binary response channel, label-specific targets, and common-reference identities from Candidate-C5 Appendices C--F;
- dictionaries of sizes `ceil(exp(64 N times the component scale squared))`;
- exact finite Walsh characters and signed coordinate mixtures;
- scalar all-n q witness and the printed splice inequalities;
- existing component constants may be reduced only by a fixed positive `rho`-dependent factor if required by the common pair.

The inventory does not assume the mechanisms are compatible in one pair. Compatibility is the K0 proposition to be proved or killed.
