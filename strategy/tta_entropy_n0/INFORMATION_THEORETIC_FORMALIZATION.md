# TTA-ENTROPY-N0 Information-Theoretic Formalization

**Status:** `EXACT POPULATION/FINITE-SUMMARY FORMALIZATION — NOT A NEW PROOF PROGRAM`

## World class and observations

A world is

`W=(P_S(X,Y),P_T(X,Y),f,U)`

with binary `Y`, fixed `f_theta(x)=sigma(theta z(x))`, `theta_0=1`, and the
fixed entropy-quantile update `U`.  Within each world,
`P_T(Y|X)=P_S(Y|X)`.  The population observations are the frozen objects

`O_1=(f,U,Law_S(Q),E_S[Y|Q],Law_T(h(Q)))`,

`O_2=(f,U,Law_S(Q),E_S[Y|Q],Law_T(Q))`,

where `Q=f_1(X)`.  Their sigma-fields are `sigma(O_1)` and `sigma(O_2)`.
For finite source/target sample sizes `(n,m)`, the corresponding experiment
reveals only `n` i.i.d. source pairs `(Q,Y)` and `m` i.i.d. target `Q` values
(or their entropies at level 1), together with public `(f,U)`.

Worlds `W,W'` are observation-equivalent at level `j` when the probability
laws of the complete `O_j` experiments coincide.  For the exact eight-atom
pair, equivalence holds at both levels, in population and for every finite
`(n,m)`.

## Target and certificates

Let

`R_T,W(theta)=E_T[ -Y log f_theta(X) -(1-Y)log(1-f_theta(X)) ]`

and let `v=-L_U'(1)>0` be the common update direction.  The target functional
is

`D(W)=v R'_{T,W}(1)`.

An exact sign certificate at level `j` is any measurable
`C_j:sigma(O_j)->{-1,0,+1}`.  A uniform guarantee over a declared world class
requires `C_j(O_j(W))=sign D(W)` for every world.  A sound one-sided
certificate maps to `{SAFE,REJECT}` and may output `SAFE` only if `D(W)<=0`;
always rejecting is sound but supplies no beneficial-update certification.

## Exact two-world consequence

For the reconstructed pair `(W_A,W_B)`,

`Law_A(O_2)=Law_B(O_2)` and hence also `Law_A(O_1)=Law_B(O_1)`,

while

`D(W_A)=-v[a/40+3b/20]<0<D(W_B)=v[a/40+3b/20]`.

Consequently, an exact deterministic certificate must return the same answer
in both worlds and is wrong in at least one.  Under the uniform prior on the
two worlds, every randomized sign certificate has error at least `1/2`; random
guessing attains `1/2`, so this binary decision constant is sharp.  Every
sound one-sided certificate must reject the shared observation and therefore
cannot certify the beneficial World-A step.  These are the standard decision
consequences of zero total-variation distance between the two experiments.

The same statement holds for every finite `(n,m)`: the complete finite
summary experiments have exactly the same distribution, not merely close
distributions.  Thus no concentration or asymptotic lift is needed.  This
finite-sample extension is routine and is not an independent bridge.

## Interface separations

1. **Full source labeled population.** Equivalence fails because the worlds
   swap subtype-conditioned label probabilities.  The construction cannot
   lower-bound a certificate that receives `P_S(X,Y)`.
2. **Target covariate identities alone.** Their target marginal is common, so
   unlabeled identities alone do not distinguish the worlds.  Combined with
   full source labeled information, however, pure covariate shift and full
   support identify target risk by reweighting.
3. **Only the calibration curve.** Equivalence holds, but the restriction
   deletes the association between subtype identity and conditional
   correctness.  Whether this is a natural deployed monitor is a paper-floor
   question, not a mathematical premise.
4. **Entropy versus prediction marginal.** N1 could exploit
   `h(q)=h(1-q)`, but N2 does not: the entire four-point target `Q` law is
   identical.  N2 is therefore strictly stronger than the entropy-only
   observation statement.
5. **Localized information.** Atom-conditioned correctness, density ratios
   associated with retained source labels, or a sufficient representation can
   break this pair.  The construction gives no minimality theorem for any one
   such augmentation.

## Loss and algorithm boundaries

The result concerns the fixed update and binary cross-entropy.  For positive
temperature parameters the hard prediction is unchanged, so local zero-one
risk has no sign reversal.  The pair does not imply a minimax lower bound for
arbitrary adaptation algorithms, and it supplies no finite-step sharp radius
beyond the existence of a sufficiently small positive step by continuity.

## Formalization verdict

The exact pair legally proves the frozen N2 certificate impossibility, with
N1 and N0 as consequences.  The proof is a zero-distance two-world decision
argument once the finite table is written.  No N3 minimal-information or
positive no-harm boundary follows.

