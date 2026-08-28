> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# G07 ICLR Research-Value Audit

**Audit date:** 2026-08-08  
**Scope:** research-value assessment only. This document does not propose a theorem, proof or construction.  
**Question:** under low inherent Bellman error and anchor-style feature single-policy coverage, does requiring the covered comparator to be globally optimal improve the misspecification dependence from \(\widetilde O(\sqrt{\varepsilon_{BE}})\) to linear, or can the square-root lower bound be retained?

## 1. Naturalness of the formulation

| Question | Assessment |
|---|---|
| Is a covered optimal policy the standard offline-RL target? | Yes. Offline policy optimization normally seeks the MDP's optimal policy while assuming data coverage only for that target, rather than for every policy the learner may consider. |
| Is this more natural than an arbitrary covered comparator? | For optimal control, yes. Arbitrary-comparator guarantees are stronger, but the optimal-policy specialization is the primary learning objective, not an artificial exception. |
| Is optimal-policy coverage realistic? | It is an interpretable conditional assumption: the behavior data contain the feature/occupancy directions needed by the target optimum. It can fail in practice and is not directly verifiable without environmental knowledge, so it must not be sold as universally realistic. |
| Is the condition recognized in prior literature? | Yes. Single-policy concentrability, optimal-policy density-ratio coverage and partial-coverage analyses routinely isolate coverage of \(\pi^\star\). The exact feature-mean coefficient here is unusually weak, but the comparator choice is standard. |
| Is the fork created only by wording in the anchor? | No. The anchor upper proof never uses optimality, while its lower construction obtains coverage by deliberately making the comparator suboptimal. The specialization cuts across the two proof mechanisms. |

**Naturalness verdict:** pass. The condition narrows the theorem in a standard, semantically meaningful direction without adding a bespoke structural assumption.

## 2. ML consequence

For a representation error \(\varepsilon_{BE}=10^{-4}\), linear propagation is of order \(10^{-4}\), whereas square-root propagation is of order \(10^{-2}\), before dimension, horizon and logarithmic factors. This is not a cosmetic exponent change.

- **Representation quality:** a linear answer would show that global optimality protects offline control from the robustness loss paid when evaluating arbitrary policies. A square-root lower answer would show that even an optimally covered target cannot prevent small Bellman misspecification from being amplified.
- **Coverage:** the fork asks whether target-policy feature coverage controls only statistical uncertainty or also mitigates representation misspecification. The lower construction shows those roles can be decoupled for a nonoptimal target; G07 asks whether optimality reconnects them.
- **Policy safety:** the result would calibrate how conservatively one should interpret a small empirical/structural Bellman error when deploying a policy from fixed data. This is conceptual guidance, not by itself a certified practical safety guarantee.
- **Representation/data design:** a structural resolution could identify whether data need only cover the optimal occupancy feature or must also cover directions needed to distinguish greedy actions under representation error. That distinction is potentially actionable. The audit does not claim such a principle has already been derived.
- **Scope limitation:** the current formulation is finite-horizon, known-feature, linear and theory-first. Any practical claim must remain modest unless the eventual result exposes a portable condition beyond the stylized model.

**Consequence verdict:** pass, with a material but theoretical ML consequence. Practical relevance alone would not carry the paper.

## 3. Paper completeness under either answer

### Branch A: a linear upper answer

| Issue | Audit judgment |
|---|---|
| Is a linear upper bound alone enough? | Potentially, only if it holds under the anchor's original low-IBE/data/coverage assumptions and is computationally meaningful. A proof that adds policy completeness, model realizability or broad coverage would not answer G07. |
| Is a matching lower bound needed? | Strongly preferred. At minimum the paper must explain why linear dependence is the right scale, not merely improve one analysis. A matching linear misspecification obstruction or a sharp separation from arbitrary comparators would make the exponent claim complete. |
| Is a necessary-and-sufficient condition needed? | Not mandatory if the optimality-aware mechanism is itself clean and general, but a structural characterization would substantially strengthen the paper. |
| General function classes? | Not mandatory for the first resolution. Some abstraction of the key optimality mechanism beyond one linear proof would help. |
| CPU synthetic demonstration? | Feasible and useful as a diagnostic illustration; not a substitute for the theorem. No GPU-scale experiment is needed. |
| Complete story possible? | Yes: optimality changes robustness, the current smoothing reduction loses that information, and the resolution identifies the missing structural principle. A constant-factor proof cleanup would not be sufficient. |

### Branch B: a square-root lower answer under an optimal comparator

| Issue | Audit judgment |
|---|---|
| Is the lower bound alone enough? | More nearly yes, because it would match the anchor's existing arbitrary-comparator upper bound in the target exponent and close the fork. It still needs a transparent principle rather than an opaque gadget. |
| Is a matching upper bound needed? | The anchor already supplies the relevant \(\widetilde O(\sqrt{\varepsilon_{BE}})\) upper bound for any covered comparator; the paper must state and verify that the assumptions align exactly. |
| Is a necessary-and-sufficient condition needed? | Not required, but explaining why optimal occupancy coverage cannot reveal optimal action/value information would elevate the contribution. |
| General function classes? | Not required if a constant-dimensional lower bound is sharp, though a reusable reduction or broader implication would improve impact. |
| CPU synthetic demonstration? | Fully feasible and optional. Exhaustive evaluation of a finite family could make the indistinguishability mechanism legible. |
| Complete story possible? | Yes: even ideal target-policy feature coverage does not prevent square-root amplification; the same exponent is algorithmically achievable and information-theoretically necessary. |

**Paper-completeness verdict:** at least one branch can support a full ICLR theory paper, but merely resolving the sentence in the anchor without a structural interpretation would be below the bar.

## 4. Expected technical depth and risk

- **Upper branch:** the proof audit locates the square root at the \(\varepsilon_{BE}/\sigma\) derivative loss used to manufacture policy completeness, combined with perturbation stability. Global optimality is discarded by the current arbitrary-policy evaluation reduction. A real resolution therefore needs an optimality-aware analytical object or a different control-to-estimation reduction; constant tightening is insufficient.
- **Lower branch:** the existing family keeps the comparator covered by placing it in the second feature coordinate, while the truly optimal action uses the uncovered first coordinate. Forcing the same policy to be both optimal and covered threatens the hidden-bit indistinguishability, low IBE, constant dimension and \(\Theta(\sqrt{\varepsilon_{BE}})\) separation simultaneously.
- **Direct proof modification:** unlikely on either side. The upper proof would have to replace a structural lemma; the lower proof would have to re-engineer the information/coverage geometry.
- **Depth:** sufficient for ICLR if resolved cleanly. The tension is between optimality, representation closure and partial coverage, not a missing logarithm.
- **Failure probability:** high. It is plausible that the exact weak coverage coefficient allows pathological instances but that proving them while retaining low IBE is difficult; conversely, optimality alone may be too weak to support a new algorithmic lemma.
- **Largest obstacle:** simultaneously using global optimality without assuming extra observability. Upper proofs need information not manifest in the dataset; lower proofs must hide that information while keeping the optimal occupancy feature covered.

## 5. Five-reviewer panel

| Role | Core judgment | Likely score driver | Required response |
|---|---|---|---|
| Offline-RL theory expert | The fork is technically legitimate and sits at a known fault line between Bellman completeness and single-policy coverage. | Exact assumption alignment and a genuinely new optimality/coverage argument. | Separate IBE from policy completeness and density-ratio/model realizability; match the anchor's norms and coverage coefficient exactly. |
| General ICLR / deep-learning reviewer | The exponent difference is understandable, but the linear-known-feature setup may look remote from modern deep RL. | A crisp conceptual message and evidence that the mechanism is not notation-specific. | Explain the representation/coverage implication in plain ML terms; include a small reproducible illustration if useful; avoid claims about neural-network practice not established by the theory. |
| Hostile Reviewer 2 | “This only answers one sentence in a 2024 paper; the construction/lemma is tailored and incremental.” | Whether the result yields a reusable principle or merely patches the anchor. | Show a sharp separation or impossibility principle under unchanged natural assumptions. If the result is only a local proof edit, the attack stands. |
| Practical-ML reviewer | Optimal-policy coverage is unknowable and the result may not change an algorithm or benchmark. | Whether the conclusion changes how representation error and dataset support should be diagnosed. | Admit non-verifiability, give a conditional design interpretation, and avoid presenting the theorem as a deployment guarantee. This concern can only be partially answered without broader empirical work. |
| Area Chair | Worth accepting if the work cleanly closes the exponent under the weakest recognized target-policy coverage and explains why optimality does or does not help. | Novelty saturation, matching result, technical clarity, and structural insight. | The paper must stand independently of the anchor's open-problem wording and survive comparison with 2024--2026 partial-coverage/Q-star work. |

## 6. Reject-level attacks

| Attack | Severity | Can it be answered without artificial assumptions? | Audit response |
|---|---|---|---|
| 1. “It is only a one-line open problem and therefore incremental.” | High | **Yes, conditionally.** | Only a result exposing a general optimality--coverage--misspecification mechanism answers it. A narrow algebraic patch would fail. |
| 2. “A lower bound at \(H=d=2\) and four actions is a toy.” | High | **Yes.** | Constant-dimensional sharp impossibility is a strength if it isolates the phenomenon and exactly matches the upper exponent; the exposition must make the principle transparent. |
| 3. “Linear dependence is already known under approximate value iteration, policy completeness or model realizability.” | High | **Yes.** | The theorem audit shows those results use generative/all-policy access or stronger closure/model assumptions that exclude the target difficulty. The final work must maintain the anchor assumptions. |
| 4. “Optimal-policy coverage is unverifiable and unrealistic.” | High | **Partially.** | It is standard and interpretable in offline-RL theory, but not directly testable. The paper can justify it as the weakest target comparator premise, not as a universal practical condition. |
| 5. “There is no practical algorithm or benchmark consequence.” | Medium--high | **Partially.** | A linear upper branch should be computationally explicit; a lower branch can be valuable without a new algorithm if it sharpens representational safety limits. A CPU illustration helps but cannot manufacture practical impact. |
| 6. “Recent Q-star approximation/partial-coverage work has already superseded the framing.” | High | **Yes.** | Liu--Snyder--Wei (2026) proves a different exact-realizability hardness phenomenon under density-ratio coverage. The eventual paper must explicitly distinguish decision ambiguity from positive-IBE exponent amplification. |
| 7. “The square root is just a squared-error convention.” | Fatal if true | **Yes.** | Here \(\varepsilon_{BE}\) is an unsquared uniform error. The equivalence audit separately normalizes MSE-based neighboring theorems. |
| 8. “Any linear result will secretly assume extra policy completeness or optimal-action coverage.” | Fatal if true | **Unknown until a result exists.** | This is the decisive integrity check. Adding such an assumption would change the question and reduce the outcome to `OPEN-BUT-NOT-ICLR-SCALE` for this project. |
| 9. “The upper algorithm is theoretically polynomial but unusable; an exponent improvement has little value.” | Medium | **Partially.** | Computational relevance matters for the upper branch, but the fork also has an information-theoretic representation meaning. Complexity claims must be explicit. |

**Strongest unresolved attack:** the eventual resolution may be too anchor-specific to yield a reusable structural message. This risk is genuine but does not make the audited question intrinsically sub-ICLR-scale; it sets the acceptance bar for Idea Generation.

## 7. Ten-gate terminal scorecard

| Gate | Finding |
|---|---|
| 1. Defensible novelty saturation | Pass: three successful independent routes plus documented/compensated failures; full forward census and two cross-formulation passes. |
| 2. No closing theorem | Pass: no equivalent positive-IBE, globally optimal, feature-covered offline theorem found. |
| 3. Natural formulation | Pass: standard target-policy specialization. |
| 4. At least one structural branch | Pass: either branch changes whether global optimality mitigates misspecification under partial coverage. |
| 5. Genuine proof obstacle | Pass: upper smoothing derivative loss and lower coverage/optimality conflict are both structural. |
| 6. Clear ML consequence | Pass, theory-first: representation error amplification and the role of target coverage. |
| 7. Complete ICLR story possible | Pass, conditional on a sharp result plus structural interpretation; a local patch alone fails. |
| 8. No artificial strengthening required by the question | Pass: the audited question keeps the anchor assumptions and only requires the comparator to be the true optimum. |
| 9. CPU-only feasibility | Pass: theory and any diagnostic finite-MDP verification require no large-scale compute. |
| 10. AC can state an acceptance reason | Pass: “The work sharply establishes whether global optimality protects offline control from Bellman-misspecification amplification under the weakest recognized target-policy feature coverage.” |

## 8. Research-value verdict

**Verdict: `SURVIVE-TO-IDEA-GENERATION`.**

This verdict authorizes only a subsequent, controlled Idea Generation round. It does not assert that a publishable theorem exists, does not endorse either answer branch, and does not lower the paper bar because G07 is the last gap. The direction survives because novelty coverage is defensible, the formulation is standard, no closing theorem was found, both proof sides expose a real obstruction, and at least one exact resolution can support a coherent ICLR-level theory story without adding artificial assumptions.
