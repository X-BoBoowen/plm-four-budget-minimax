# R6-P04 Frozen Probe Target

**Status:** pre-observation freeze.  
**Parent:** the immutable `R6-P04` Card in `PROGRAM_CANDIDATES.md`.  
**No-drift rule:** this probe may neither replace the ReLU learner, add replay, assume a feature oracle, nor turn the scalar special case into the Main Theorem.

## Population/model convention

Let `sigma(z)=max(0,z)` with derivative convention `sigma'(z)=1` for `z>0` and `0` for `z<=0`. The scalar restriction uses

`f_w(x)=sigma(wx)`, `ell(w;x,y)=1/2 (f_w(x)-y)^2`,

one-pass SGD `w^+=w-eta grad ell`, `0<eta<1`, and `w_0>0`. Define

- `A=(1,-c)` for `c>0`;
- `B=(-1,1)`;
- schedules `I_1=A^m B^n` and `I_2=B^n A^m`, `m,n>=1`;
- `q=1-eta`.

All inequalities are strict; parameter choices for which an iterate equals zero are excluded and receive no limiting interpretation.

## B1 target

Define the first crossing time

`k_* = min {1<=k<=m : q^k (w_0+c)-c < 0}`

when the set is nonempty, and `w_A=q^{k_*}(w_0+c)-c`.

Prove or refute analytically:

1. If no crossing occurs, both schedules have identical final parameter and loss.
2. If crossing occurs, then
   `w_BA=w_A` and `w_AB=q^n(w_A+1)-1`.
3. For the B-example loss,
   `ell_B(w_AB)=q^(2n) ell_B(w_BA)`.
4. If additionally `w_A != -1`, the average empirical-risk separation on the shared multiset is
   `R(w_BA)-R(w_AB)= n/[2(m+n)] (1-q^(2n))(w_A+1)^2 > 0`.

This is the B1 finite analytic statement. Even a complete proof is not automatically a positive signal because it may be ordinary piecewise-affine iteration.

## Matched-surrogate target

Independently certify that `I_1,I_2` have exactly the same:

- example multiset and targets;
- static empirical-risk function `R(w)`;
- initial value, gradient and Hessian of `R` at `w_0`;
- initialization, number of SGD updates and step-size multiset.

Then certify distinct terminal B loss under the crossing/nondegeneracy conditions. This is the frozen ML-specific witness.

## B2 first unavoidable obligation

The Main Theorem requires a finite-width, `k`-feature activation-access graph. The probe does **not** attempt the full lift. It tests the first necessary implication:

> Does a collection of robust scalar gate-crossing margins imply that edge-wise activations compose into a schedule-level guarantee without an additional neuron--feature assignment or symmetry-breaking assumption?

A proof must use only the Card's frozen assumptions (finite width `r>=k`, separated feature cones, strict margins and the same one-pass SGD). A counterexample showing that width and cone separation do not themselves allocate distinct neurons is a negative certificate against B2.

## Signal criterion

A positive signal requires both (i) a result beyond routine switched-affine algebra and (ii) a direct, assumption-legal B2 edge-composition lemma. B1 plus the witness alone is explicitly below threshold. Failure of B2, or a need for an initialization/assignment oracle, kills the Program at the paper-level target without invalidating B1.

