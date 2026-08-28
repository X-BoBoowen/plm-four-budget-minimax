# Round-7 Representative-Mechanism Audit

This file specifies mechanism-bearing families only.  It does **not** specify a
proof kernel, experiment, candidate theorem, or positive proof signal.

## Mechanism-preservation table

| Gap | Full-target mechanism | Smallest representative family and exact object | Preserved exactly? | Required lift | Fatal risk |
|---|---|---|---|---|---|
| R7-G01 | exact deletion can force the central learner to remember distinctions among version spaces that ordinary learning can discard | a dimension-growing sequence of finite incidence systems `(X_m,H_m)` with `e(H_m)->infinity`; central memory state `S(D)`; exact update for every deletion subset; version-space equivalence classes and deletion traces are explicit finite objects | yes: the same central state, arbitrary deletion quantifier and exact realizability/ERM target appear | translate one structural compression/decompression principle from the incidence system to arbitrary finite classes; ERM reduction is source-backed | a hand-picked fixed class would only lower-bound one instance; a ticket per sample would change access; a construction that merely writes the answer table into memory would inject the result |
| R7-G02 | an adaptive injector reacts to the learner, so prediction certificates must remain valid under the same feedback channel without knowing the clean marginal | a dimension-growing family of finite clean-label concept classes represented by shattered/certificate trees; each round mixes an unknown i.i.d. clean draw with an adaptively chosen injected point; learner observes the identical labeled stream and chooses label/abstain | yes: unknown marginal, adaptive feedback, clean labels and combined mistakes/false-abstentions are retained | one combinatorial-to-algorithmic bridge that either produces adaptive robust certificates from the right class property or yields a finite-VC linear-error family; online reduction templates are source-backed | an oblivious precomputed sequence would delete the mechanism; known-distribution sampling would add an oracle; a fixed VC-1 example can prove a rate lower bound but cannot alone settle the all-class boundary |

## R7-G01 decision audit

1. **Decisive mechanism.** Central memory must preserve precisely those sample
   distinctions that can become outcome-relevant after an arbitrary future
   deletion.
2. **Carrier object.** The bipartite concept--point incidence relation induces
   version spaces and deletion-trace equivalence classes.  Their number and
   refinements grow with `m`; this is not a two-atom surrogate.
3. **Asymptotic degrees of freedom.** Both `|X_m|`, class size and eluder depth
   may grow, while memory is measured in bits as a function of `n` and the class
   dimensions.  The order is: class fixed for an instance, initial sample
   received, state stored, arbitrary deletion subset revealed, exact output
   required; then the family index tends to infinity.
4. **Positive decision type.** A central state construction whose size is
   controlled by an explicit combinatorial compression object on every member
   of the family would make the same structural bridge plausible for general
   finite classes.
5. **Negative decision type.** A dimension-growing family with bounded proposed
   control parameters but super-polynomial/linear central-state requirement,
   certified by distinct deletion traces, would close the central mechanism.
6. **Independent lifts.** No representation or nonlinear ML lift is required:
   the microcosm already is the exact learning--unlearning problem.  Moving from
   realizability to white-box ERM has a stated source reduction; agnostic/deep
   unlearning is not part of this gap.
7. **Injection audit.** No schedule, spectral filter, clipping, tuning oracle or
   target memory exponent is inserted into the family.

## R7-G02 decision audit

1. **Decisive mechanism.** Adaptivity lets injected examples depend on the
   learner's past actions; a valid safe-prediction certificate must survive that
   dependence while distinguishing clean rounds under an unknown marginal.
2. **Carrier object.** The concept-class tree records label consistency,
   certificate sets and adversarial response branches.  The game uses the same
   round-by-round sigma-field as the full problem.
3. **Asymptotic degrees of freedom.** Horizon `T`, domain and class/tree size
   grow; VC dimension stays finite for each class.  The adversary selects after
   past observations but before the learner's current randomized action under
   the source convention.  Error and erroneous abstention are accumulated on
   their native round types.
4. **Positive decision type.** A class property implied by finite VC that
   supplies adaptive robust witnesses/reductions with sublinear combined error
   would support the full target.
5. **Negative decision type.** A fully specified finite-VC class, unknown clean
   marginal and adaptive injection strategy forcing linear combined error would
   close universal learnability in this interface.
6. **Independent lifts.** The online algorithm/lower-bound templates already
   exist in the same model.  The sole nonstandard bridge is the structural
   implication (or separation) between finite VC and adaptive certifiability;
   no foundation-model transfer is claimed.
7. **Injection audit.** The claimed behavior cannot be placed into an oblivious
   schedule, a target-aware abstention threshold or a marginal-sampling oracle.

## Closed-family representativeness diagnoses

| ID | Diagnosis |
|---|---|
| R7-T08 | The DP question quantifies over sequences of finite classes. A fixed threshold/point-function family may illustrate known lower bounds but a negative result does not close existence elsewhere, while a positive result does not support all classes. A “representative” family would already have to be the sought separation or general construction. |
| R7-T11 | The knapsack/information-allocation family contains a mixture-capacity phase transition but not learned representation or optimization. A positive calculation would still require two independent lifts to a trained Transformer. |
| R7-T04/T07 | Their microcosms are unnecessary because the target residual is already decided by a primary theorem. |

## R6 failure-mode check

Neither surviving family replaces a dimension-growing tail by finitely many
atoms.  R7-G01 grows the exact deletion-trace/version-space structure; R7-G02
retains the exact adaptive feedback tree.  A positive family result therefore
addresses the full central mechanism rather than a prefactor, schedule or
hand-installed exponent.  This is mechanism eligibility only, not evidence
that either result is true.
