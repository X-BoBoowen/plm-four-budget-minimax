# Phase 1R3 Finite Proof-Kernel Audit

## Trigger result

The frozen protocol requires a full proof-kernel audit only for a record that
provisionally passes G1--G9.  **No record reached that trigger.**  R3-S01 and
R3-S02 fail G3/G4/G7; R3-S03 fails G3/G4/G7; R3-S04 fails G4/G7; R3-S05 fails
G4/G7.  Consequently no program, enumeration, symbolic proof or experiment was
run, and search failure is not used as mathematical evidence.

The following cheap triage records why no near miss deserved escalation.

## R3-S01 triage — retrieval stopping

- **Minimum object:** a finite ranked datastore, training query table, score
  array and conditional held-out relevance/noise laws.
- **Standard reduction attempted:** model selection over retrieval count `k`.
- **Direct-corollary check:** Guo et al.'s oracle count is a corollary only after
  granting its noise-law parameters; Basu et al.'s learned-retriever bound does
  not identify them.
- **Lowest-dimensional counterexample route:** two score-identical datastores
  with different held-out relevance order can reverse the optimal `k`.
- **Nonstandard obligation:** identify a sufficient statistic of the retrieval
  noise law from native learned-retriever data.
- **Independence from second breakthrough:** fails; even with identification,
  an adaptive selection/excess-risk theorem remains.
- **Disposition:** no kernel escalation.

## R3-S02 triage — weak-to-strong boundary

- **Minimum object:** finite weak predictions, unlabeled feature Gram matrix,
  declared training rule and two compatible gold labelings.
- **Standard reduction attempted:** pseudolabel learning under expansion and
  kernel gradient flow.
- **Direct-corollary check:** each source theorem already gives its own
  sufficient/negative regime; no common observable parameter is shared.
- **Lowest-dimensional counterexample route:** preserve all weak-only
  observables and flip a target-label component that changes the student's gold
  error.
- **Nonstandard obligation:** a representation-independent, gold-free bridge
  among expansion, spectra and angular dynamics.
- **Independence from second breakthrough:** fails; nonlinear pretrained-model
  transfer is a separate learning-dynamics result.
- **Disposition:** no kernel escalation.

## R3-S03 triage — watermarking

- **Minimum object:** finite alphabet, fixed length, explicit public verifier,
  encoder and bounded edit channel.
- **Standard reduction attempted:** robust coding plus digital-signature/
  pseudorandom-code security.
- **Direct-corollary check:** in symbolic edit metrics, current coding and
  cryptographic results already occupy the construction/limit axes.
- **Lowest-dimensional counterexample route:** enumerate accepting regions for
  tiny alphabets and find an edit-near forgery/removal; this refutes only that
  concrete scheme, not semantic robustness.
- **Nonstandard obligation:** reconcile public verifiability with robustness
  under one adversary and quality definition.
- **Independence from second breakthrough:** fails; semantic-quality
  observability or coding and public-key security remains separate.
- **Disposition:** no kernel escalation.

## R3-S04 triage — partial performativity

- **Minimum object:** two actions, two outcomes and two time-varying
  decompositions with the same deployed law along the learner path.
- **Standard reduction attempted:** online learning with a drifting comparator.
- **Direct-corollary check:** existing dynamic bounds take path/decomposition
  quantities as analysis parameters; they do not make them identifiable.
- **Lowest-dimensional counterexample route:** swap endogenous and exogenous
  components off the realized action path while preserving observed samples.
- **Nonstandard obligation:** a native observable variation measure equivalent
  to comparator path length.
- **Independence from second breakthrough:** fails; a minimax dynamic-regret
  theorem under that measure remains.
- **Disposition:** no kernel escalation.

## R3-S05 triage — last-iterate memory

- **Minimum object:** rational 2-by-2 zero-sum game plus a finite-memory or
  declared linear-memory update rule.
- **Standard reduction attempted:** linear systems/transfer functions for
  memory kernels and known hard 2-by-2 games.
- **Direct-corollary check:** linear-kernel/OFTRL restrictions risk becoming a
  specialization of Cai et al. 2024; A2L's output is exactly the base running
  average by Cai et al. 2025 Theorem 2.
- **Lowest-dimensional counterexample route:** paired update rules with the
  same scalar decay statistic and different phase response.
- **Nonstandard obligation:** a representation-invariant and code-checkable
  memory property.
- **Independence from second breakthrough:** fails; necessity/sufficiency of
  last-iterate rates is a separate dynamics theorem.
- **Disposition:** no kernel escalation.

## Exactness statement

No enumeration was performed, so no finite search is labeled exact.  The
counterexample routes above are specifications of falsifiers, not certificates.
No failure to find a witness is reported.
