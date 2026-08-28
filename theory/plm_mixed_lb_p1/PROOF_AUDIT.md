# Eight-Round Proof Audit

## Round 1 — complete construction

Result: pass. One public class pair, one latent coordinate/sign prior, one binary law, and one reference measure support the entire chain.

## Round 2 — implication-by-implication audit

Result: pass with one disclosed source convention. Membership is established before distributions; legality before divergence; divergence before Le Cam; the Bayes average before `inf`; and the frozen class pair before the outer `sup`. The zero-radius continuous extension is explicit.

## Round 3 — active counterexample search

Result: no certified counterexample. Public support search, treatment-only recovery, low-order moments, full difference classes, changing variance, alternative residual centering, and ceiling directions were attacked analytically in `COUNTEREXAMPLE_AUDIT.md`.

## Round 4 — boundary cases

Result: pass within theorem scope. `p=1` correctly fails as a hard family; small `n` is excluded; `rho->0`, `rho=1/4`, `Delta=0`, coordinate overlap, and both sign relations behave as the formulas predict.

## Round 5 — assumption locations

Result: pass. `ASSUMPTION_AUDIT.md` maps every source and construction assumption to its first use. No stronger model assumption or computational limitation appears.

## Round 6 — independent second moment

Result: pass. The likelihood-ratio/orthogonality derivation and the direct finite Gram/block-Fourier derivation give the same exact formula. Neither uses an asymptotic Taylor approximation.

## Round 7 — exact checker

Result: pass as a transcription audit. Tests were written first and failed because the checker module did not exist. After minimal implementation, 11/11 exact/boundary tests passed. The program exactly sums a finite dyadic mass table and all `4p^2` latent pairs using rational arithmetic. It is not theorem evidence.

## Round 8 — hostile mathematical review

Question: if the theorem is false, where is the first likely error?

Answer: first, the source's printed zero-budget notation could be read literally as undefined at `r=0`; P1 states the necessary source-intended convention and does not hide it. Second, an analyst might accidentally bound only the original propensity functions rather than `partial G_pi`; P1 handles the full pairwise difference class. Third, a missing mixture normalization or sign cross term could invalidate TV; two derivations plus exact enumeration check the subtraction and all `4p^2` pairs. No remaining false implication was found.

## Proof verdict

`CORE FULL PROOF VALIDATED`, conditional only on the explicit convention required to make the source's own zero-stochastic budget meaningful. This verdict does not decide novelty or the ICLR paper floor.
