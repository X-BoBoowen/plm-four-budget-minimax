> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B-CHAR-K2 ICLR Floor Audit

## Candidate scientific message

Existing four-budget lower theory omits approximation--learnability cross
interactions. The K2 theorem identifies their sharp capacity-truncated forms

\[
t(a\wedge t),\qquad s(b\wedge s),
\]

and matches the resulting lower law to the best nonasymptotic black-box upper
envelope over the entire budget cube.

## Contribution stack

1. A global algebraic characterization of the current upper envelope.
2. A master finite-channel lemma with two separately legal PLM orientations.
3. Two global mixed-face minimax lower theorems.
4. A unified five-term lower envelope and matching four-budget law.
5. Positive-budget robustness showing the signal is not a zero-boundary
   artifact.
6. A phase-diagram interpretation: cross error saturates at the learnable
   class capacity rather than growing indefinitely with misspecification.

## Area-Chair relevance

The question is native to modern ML theory: how approximation and stochastic
errors of generic black-box learners propagate into a low-dimensional target.
The answer changes both rate interpretation and model-selection intuition in
the imbalanced regimes highlighted by current 2026 TAME theory. It does not
depend on a large experiment or a special smoothness model.

## Paper-floor attacks

| Attack | Assessment |
|---|---|
| “Only a special-case lower bound” | defeated by the global four-budget theorem |
| “Only the P1 proof twice” | weakened by P's independent variance/channel obligations and global capacity law |
| “Upper is already published” | true, and must be credited; the contribution is the matching lower/characterization |
| “Algebra is bookkeeping” | algebra alone is; together with two lower constructions it identifies a sharp phase law |
| “No experiments” | acceptable for a sharp minimax theory paper; a future manuscript may use a lightweight diagram, not a new empirical breakthrough |
| “Direct prior theorem” | no executable same-interface reduction found |
| “TAME corollary is only asymptotic” | global claim relies on Theorem 3.1 reduction, not that corollary |

## Floor verdict

`ICLR-LEVEL IDEA/PROGRAM FLOOR PASSES; MANUSCRIPT READINESS NOT ASSESSED`.

The strongest defensible paper is a sharp characterization paper. The weakest
surviving version—two mixed-face theorems without a global upper
conversion—would be borderline; the completed global reduction is therefore
decisive. Formalization should preserve the exact source quantifiers and make
the upper reduction a named lemma.

## Credit limits

No novelty priority, “first,” new estimator, Program selection, abstract, or
paper status follows automatically from this floor audit.
