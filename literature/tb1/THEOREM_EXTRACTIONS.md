# TB-1 Theorem Extractions

**Extraction freeze time:** `2026-08-10T22:10:10.1742414+08:00`  
**Status:** `PRIMARY-SOURCE EXTRACTION — NO PROOF EXECUTION`

The displayed formulas are normalized transcriptions for audit. Page numbers
refer to PDF pages unless a printed page is stated.

## E01 — Adam under sub-quadratic generalized smoothness

- **Source:** Li, Rakhlin, Jadbabaie (NeurIPS 2023), official final PDF.
- **Identity:** Assumption 2 and Theorem 4.1, Section 4.
- **Assumption 2 transcription:** for `0 <= rho < 2`, the twice differentiable
  objective obeys
  `||nabla^2 f(x)|| <= L_0 + L_rho ||nabla f(x)||^rho`.
- **Theorem transcription:** under Assumptions 1--3 and the theorem's explicit
  Adam hyperparameter choices, with probability at least `1-delta`, the
  gradients remain bounded through the stated horizon and the average squared
  gradient is at most `epsilon^2`; the baseline gradient complexity is
  `O(epsilon^{-4})`.
- **Source-supported mechanism:** a trajectory-gradient boundedness argument
  replaces an assumed global gradient bound. The exponent is explicitly
  sub-quadratic.
- **Exact candidate boundary extracted:** `rho < 2` versus the critical
  exponent `rho = 2`, with algorithm, stochastic-gradient interface, and other
  assumptions fixed.

## E02 — In-context learnability under approximate concatenation independence

- **Source:** Wies, Levine, Shashua (NeurIPS 2023), official final PDF.
- **Identity:** Assumption 2 (PDF p. 5) and Theorem 2 (PDF p. 7), Section 4;
  Lemma 1 proof in Appendix A supplies the concentration mechanism.
- **Assumption 2 transcription:** there is `0 < c_1 <= 1` such that for all
  strings `s_1,s_2` and concepts `phi`,
  `c_1 <= P_phi(s_1 + newline) P_phi(s_2) /
  P_phi(s_1 + newline + s_2) <= 1/c_1`.
- **Theorem transcription:** for the downstream hypothesis classes and mixture
  distribution satisfying Assumptions 1--4, the stated margin lower bound and
  minimum inter-component KL condition imply efficient in-context learnability
  after pretraining, in the paper's PAC definition.
- **Source-supported mechanism:** approximate factorization converts prompt
  likelihood ratios into a sum of independent per-example log-likelihood
  terms; Hoeffding concentration makes the ground-truth component dominate.
- **Exact candidate boundary extracted:** replace Assumption 2 only by a
  dependent within-concept prompt law; preserve the mixture, pretraining access,
  margin/KL structure, and downstream conclusion.

## E03 — Mean-field Gauss--Newton from a nearly optimized linear layer

- **Source:** Arbel, Menegaux, Wolinski (NeurIPS 2023), official final PDF.
- **Identity:** Proposition 3, Section 4.2, PDF p. 6 (printed p. 5); proof in
  Appendix B.4.
- **Proposition transcription:** under invertibility of `G(u_0)`, twice
  continuously differentiable activation, and Assumption B, if
  `||nabla L(f_{w_0})||` is below the explicit threshold in equation (7), then
  the continuous-time exact Gauss--Newton dynamics is defined for all time,
  the objective converges linearly to zero, and the parameters remain in the
  prescribed radius-`R` ball.
- **Source-supported mechanism:** the threshold controls motion and keeps the
  neural tangent kernel nonsingular; finite-time blow-up is tied to singularity
  of that kernel.
- **Exact candidate boundary extracted:** remove only the nearly-optimal
  initial linear-layer condition while preserving exact continuous-time GN,
  mean-field one-hidden-layer regression, Assumptions A/B, and smoothness.

## Extraction integrity

Only these three leads were promoted to theorem-level extractions. No source
claim was extended, and every extension statement in the Source Objects is
marked `SPECULATIVE — UNPROVED — NOT NOVELTY-AUDITED`.
