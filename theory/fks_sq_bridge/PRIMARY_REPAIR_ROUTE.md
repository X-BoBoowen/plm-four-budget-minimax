# Primary Route: Reconstruct, Locate, Attempt Minimal Repair

Target and version are fixed by `TARGET_THEOREM_FREEZE.md`. This route does not attempt to prove Theorems 4.1 or 3.3.

## Numbered reconstruction

Let `a(f,g)=E_{x~rho}[f(x)g(x)]`.

1. **Product-distribution correlation.** Sherstov's theorem and KM Lemmas A.2--A.3 supply a two-bit protocol correlated with the sign matrix under `mu x rho`. External input: Sherstov Thm. 7.1. Status: accepted for this kernel.
2. **Communication-to-box correlation.** KM invokes its Appendix-D communication inequality to lower-bound a four-fold product moment of `Eval`. Status: not re-proved; no conflict found before the frozen node.
3. **Oracle predictor.** With independent `f,g~mu` and `x,z~rho`, `P_or(z)=g(z)g(x)f(x)`. Its signed correlation is exactly
   
   `E[P_or(z)f(z)] = E_{f,g}[a(f,g)^2]`.
   
   This identity is a direct conditioning calculation and is nonnegative.
4. **Good-random-string averaging.** A positive average over oracle-aided random strings can imply that a nonzero mass of such strings has weak accuracy. Those strings still encode `f(x)` from the realized target; they are not legal target-independent random features.
5. **Frozen oracle-removal step.** The paper states that `B=g(x)f(x)` is a Bernoulli variable independent of `z,g,f` and may therefore be sampled directly. In fact
   
   `Pr[B=b | f,g] = Pr_{x~rho}[g(x)f(x)=b]`,
   
   which generally depends on the pair `(f,g)`. Only independence from the fresh test point `z` is automatic. **This is the first unsupported implication.**
6. **Effect of the printed marginal decoupling.** If `B_tilde` is sampled independently with the same marginal mean, then
   
   `E[g(z) B_tilde f(z)] = (E_{f,g}[a(f,g)])^2`,
   
   whereas the oracle correlation was `E[a(f,g)^2]`. The missing term is exactly `Var(a(f,g))`.
7. **Conditioned-prior upgrade.** Even granting Eq. (7), conditioning `mu` to a bad target set changes both `g~mu` and the Bernoulli law used by `Predict_rho`. The premise for `mu'` concerns `Predict_rho^{mu'}`, not the old `Predict_rho^mu`. This is a second, downstream unsupported implication.
8. **Simultaneous distributions.** The displayed argument is for a fixed `rho`; the final line places `forall rho` inside the event over `f` without a finite cover, continuity argument, or uniform construction. Third downstream obligation.
9. **Boosting/shared embedding.** AdaBoost may query weak learners at target/transcript-dependent reweightings `rho_i`. Appendix A.3 samples from the corresponding `mu_feat_{rho_i}` but does not construct a single `E_mu` fixed before the target and initial `rho`. Fourth downstream obligation.

## Minimal-repair attempts

### Repair R1: preserve the conditional law

Sample `B` conditional on `(f,g)` exactly as `g(x)f(x)`. This restores Step 3 exactly.

- Use point: Step 5.
- Fatal cost: the sampler needs the realized target through `f(x)` or its conditional law. The resulting feature distribution depends on `f`, violating the printed ADC quantifier.
- Disposition: mathematically valid oracle repair; inadmissible theorem repair.

### Repair R2: add a prior-coherence assumption

Keep independent marginal resampling but assume, for every relevant `rho`,

`|E_{f,g~mu} a(f,g)| >= kappa > 0`.

Then the decoupled signed correlation is at least `kappa^2`. Exact preservation would require `Var(a)=0`; positive advantage only needs the weaker nonzero-mean condition.

- Use point: Step 6.
- Necessity attack: the hostile two-target prior has `E a=0` and `E a^2=1`, so some such coherence is necessary for this decoupling proof.
- Source-native audit: fail. Neither KM25's theorem nor its source definitions impose this prior/distribution coherence, and requiring it uniformly over `rho` abandons the intended unrestricted prior/distribution setting.
- Downstream audit: even this condition yields an average signed correlation, not the printed `1-delta` target mass, simultaneous-`rho`, or one shared `E_mu`.

### Repair R3: weaken to the valid averaging consequence

If a fixed target-independent sampler `Q` satisfies `E_f q_f >= p`, where `q_f` is its conditional good-feature probability, then for `0<c<1`,

`Pr_f[q_f >= cp] >= p(1-c)/(1-cp)`.

This follows by the same bounded-random-variable inequality. The guaranteed target mass is only order `p`, not `1-delta` for arbitrary small `delta`.

- Disposition: valid conditional lemma, but it weakens the target-mass quantifier and does not imply Theorem 4.1.

## Repair certificate verdict

No admissible minimal repair was certified. R1 changes legal access; R2 adds a non-source-native assumption and leaves three independent obligations; R3 weakens the conclusion below the printed ADC theorem. Therefore the status is:

`PARTIAL STRUCTURAL RESULT — NO CLAIM-LEVEL REPAIR CERTIFICATE`.

