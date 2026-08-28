# Frozen Adversarial Falsifier

Freeze time: `2026-08-23T19:18:15.0821566+08:00`.

The sole falsifier attacks, in order:

1. equality of the two sign-averaged reference laws at all six atoms;
2. leakage from the treatment second moment `v0+eta^2`;
3. the `kappa=gamma+Delta eta` correction in the outcome class complexity;
4. zero or negative reference atoms;
5. any term in `K_0,K_1` not bounded by a tuple constant times `s^2`;
6. incompatibility between the frozen dictionary size, divergence, and M1
   stochastic budget;
7. a zero target gap for positive `s,b`;
8. singleton variance intervals;
9. both tuple limits `v_->0` and `v_->B0^2` from below;
10. `b=0`, `s=0`, `b<<s`, and `b>>s`;
11. `n=1`, `n=16`, and `s^2=q`;
12. a public-pair or `sup inf sup` quantifier reversal.

The validation suite must first contain fixtures that deliberately violate
reference equality, mass normalization, and kernel equality and must fail
before a verifier is written. A target-level counterexample controls over all
positive work. A route defect without such a counterexample cannot be called
target refutation.

