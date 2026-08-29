# Scientific result

## Model and information order

Master-R13 studies a bounded conditional-mean PLM

```text
Y = beta_0 T + mu_0(X) + epsilon,
T = pi_0(X) + u,
```

with `E[u|X]=0`, `E[epsilon|X,T]=0`, and conditionally constant `E[u^2|X]=v`. The exact model, envelopes, represented public classes, and compatible-law family are stated in [main.tex](../paper/master_r13/main.tex) and guarded by [ASSUMPTION_LEDGER.md](../paper/master_r13/ASSUMPTION_LEDGER.md).

For a legal public pair `Gamma`, the decision rule may depend on the pair, fixed parameters, declared budgets, and data, but not on the unknown law or a latent hard label. The outer risk order is

```text
sup_Gamma inf_{Borel delta_Gamma} sup_{P in P(Gamma)}
    E_P |delta_Gamma(Z_1:2n) - beta(P)|.
```

The pair may vary with the public sample size and budget cell, but is fixed before data and before the hard label. This is a pair-specific information-theoretic result, not one common learner across all public pairs.

## Notation

The controlling notation is

```text
q = n^(-1/2)
A = a + s^2
B = b + t^2
M = (s ∧ t)^2
O = t(a ∧ t)
P = s(b ∧ s)
X = AB + M + O + P.
```

Here `a,b` are approximation budgets and `s,t` are stochastic/localized-complexity budgets. All four are known pre-data upper certificates, not observed nuisance errors and not estimates learned from the same data. See [equation `eq:terms`](../paper/master_r13/main.tex) and the [manuscript claim ledger](../paper/master_r13/MANUSCRIPT_CLAIM_LEDGER.md).

## Three-stratum theorem map

The exact statement is Theorem 1 in [Master-R13](../paper/master_r13/main.tex) and in the [controlling PDF](../paper/master_r13/main.pdf). All substantive main text, including the complete Conclusion, ends on page 9; page 10 starts non-counted material.

| Stratum | Condition | Result | Guard |
|---|---|---|---|
| E | `v_- > B_0^2` | the experiment is empty; no numerical minimax rate is assigned | do not define a value by a convention for `sup emptyset` |
| I | `0 < v_- < B_0^2` | `c_rho(q+X) <= R <= C_rho(q+X)` for every `n>=1` and budget tuple | constants depend on fixed `rho` and are not uniform at saturation |
| S | `v_- = B_0^2` | `3/(128 sqrt(n)) <= R <= 1/sqrt(2n)` | all-pair upper, but the outer lower is witnessed by one legal singleton pair |

The “four-budget characterization” refers to this theorem field. It is not a universal assertion about PLMs.

## Result components

| Component | Status | Public location |
|---|---|---|
| Pair-specific global upper | proved in the stated field; architecture inherited from TAME | Proposition 2 in [main.tex](../paper/master_r13/main.tex), the preserved R10/C8 [proof replay audit](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_REPLAY_AUDIT.md), and the PDF's Appendix B |
| `q` and `P` lower mechanisms | proved | [Appendix C source](../paper/master_r13/appendices/C_q_p_lower.tex) |
| `O` lower mechanism | proved | [Appendix D source](../paper/master_r13/appendices/D_o_lower.tex) |
| `ab` lower mechanism | proved | [Appendix E source](../paper/master_r13/appendices/E_ab_lower.tex) |
| `M` lower mechanism | proved | [Appendix F source](../paper/master_r13/appendices/F_m_lower.tex) |
| Lower assembly and constants | proved | [Appendix G source](../paper/master_r13/appendices/G_lower_assembly_constants.tex) |
| Empty/saturation boundary | proved | [Appendix H source](../paper/master_r13/appendices/H_boundary.tex) |
| Same-public-pair coexistence | proved as a secondary engineered cellwise statement | Proposition 3 and [Appendix L source](../paper/master_r13/appendices/L_same_pair_lower.tex) |

The public mirror excludes the current Appendix A and Appendix B source files. Their source hashes and exclusion classes are retained in [EXCLUSION_LEDGER.tsv](../manifests/EXCLUSION_LEDGER.tsv); the compiled proof is in the controlling PDF, and the public [proof replay audit](../audit/plm_4b_c7_final_bounded_revision_r0/PROOF_REPLAY_AUDIT.md) records the final bounded repair.

## Contribution map

### Primary contribution

The primary contribution is matching necessity of

```text
O = t(a ∧ t),    P = s(b ∧ s).
```

The mechanisms are directional, not relabelings of one another inside a fixed experiment. With `q` suppressed only to compare nuisance orders, each produces `r^2` versus the inherited `r^3` envelope on an explicit legal ray. The detailed witness differential is in the [lower-bound section of main.tex](../paper/master_r13/main.tex).

### Inherited components

- TAME supplies the two-branch editing/calibration upper architecture.
- Gu–Yin–Cai–Fan supply the inherited `q+AB+M` lower structure.
- The structure-agnostic/fixed-pilot framing and fuzzy/product-testing tools have prior ancestry.

The archive claims only the field-specific closure and new directional necessity on top of this inherited structure.

### Secondary contribution

For each fixed legal sample-size/budget cell, one engineered finite public pair realizes all five `q/P/O/ab/M` component inequalities in one compatible-law family. Active native hard-law families coexist in that pair; an inactive named splice may reuse the common `q` subfamily rather than define a distinct native family. The pair may depend on the cell. This does not provide a natural class, a pair fixed across cells, a hidden component tag, an unknown-budget theorem, or a common efficient rule.

## Explicit nonclaims

No public document should infer any of the following from the theorem:

- a finite-space matching theorem;
- heteroskedastic or unknown-variance extension;
- estimated or adaptive budgets;
- one common rule across public pairs;
- computational efficiency or implementable oracle access;
- confidence intervals or asymptotic inference;
- causal or potential-outcomes identification;
- general-functional or universal PLM characterization;
- empirical or simulated performance superiority;
- priority, firstness, or a collision-free literature field.

For exact proof locations, continue to [THEOREM_AND_PROOF_INDEX.md](THEOREM_AND_PROOF_INDEX.md).

Master-R13/Candidate-C11 are controlling; Master-R12/Candidate-C10 are their immediate parent, while Master-R11/Candidate-C9 and Master-R10/Candidate-C8 remain earlier historical lineage. Formal progress remains 92%; 95% is not adopted. Author review and responsibility are recorded, but independent external-human peer review or audit is not established. The archive is not submission, acceptance, novelty, priority, OpenReview, or arXiv evidence.
