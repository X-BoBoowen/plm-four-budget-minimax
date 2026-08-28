# JDP-B1-FORMULATION-A0 Source Ledger

Status: `PRIMARY FULL-TEXT AUDIT COMPLETE`  
Search date: `2026-08-13`  
Evidence rule: abstracts, snippets and search non-hits carry no theorem credit.

## 1. Mandatory baseline full texts

| ID | Primary full text and current status | PDF SHA-256 | Exact loci | Interface finding |
|---|---|---|---|---|
| JF-M1 | Achraf Azize and Debabrota Basu, *Open Problem: What Is the Complexity of Joint Differential Privacy in Linear Contextual Bandits?*, COLT/PMLR 247 (2024), official proceedings PDF | `CE6285909BAB7BE7587B3C68A417A6B8969D4A09C341019663EF39665BBF889E` | p. 1 Eq. (1); p. 2 Defs. 1--2, regret, Q1--Q3; p. 4 endpoints | Controlling source. Future-only JDP, context and selected reward private, arbitrary/adversarial prose. No norm, reward-sensitivity, privacy-range or exact adversary quantifier closes the minimax class. |
| JF-M2 | Roshan Shariff and Or Sheffet, *Differentially Private Contextual Linear Bandits*, NeurIPS 2018, official proceedings PDF | `2CE930F08FEBD4AABE643B038BC8670E1C2B098720CF8B7D4E23FC7ADD7836EC` | p. 2 Def. 1; pp. 4--5 Assumptions 1--6; p. 5 Thm. 5; p. 6 Thm. 8; pp. 7--8 Cor. 10/12 | Ancestor is future-only JDP. The upper route requires bounded action, mean, parameter and a bounded realized action--reward row for privacy. Its correction grows with `T`. |
| JF-M3 | Jiahao He, Jiheng Zhang and Rachel Q. Zhang, *A Reduction from Linear Contextual Bandit Lower Bounds to Estimation Lower Bounds*, ICML/PMLR 162 (2022), official proceedings PDF | `9245F8D379639C2B3B79B58E4575912E55A9FC9244CC6C84D203A7A0749179D4` | pp. 3--4 generic model/privacy; pp. 8--9 Prop. 4.3 | Context matrices are i.i.d. over time; the JDP clause protects future actions. Prop. 4.3 yields the additive `d/(epsilon+delta)` endpoint, not a nonstationary/adversarial growing lower. |
| JF-M4 | Fan Chen, Jiachun Li, Alexander Rakhlin and David Simchi-Levi, *Beyond Covariance Matrix: The Statistical Complexity of Private Linear Regression*, arXiv:2502.13115v2, 2025-11-05 | `FA6D1906437B5F63FE66C95A3DB8C1417485FAFEEF67086E909C7EE5DB4AD333` | p. 4 model; p. 20 Def. 7; p. 23 Thm. 6.2 | Current v2 verified. Contexts are i.i.d. from one `P`, records are bounded, and JDP protects `a_{-t}`. Thm. 6.2 has a `T`-independent privacy term but is not an adversarial-context theorem. |
| JF-M5 | Sahasrajit Sarmasarkar, *Shuffle and Joint Differential Privacy for Generalized Linear Contextual Bandits*, arXiv:2602.00417v2, 2026-04-27 | `CA9337688C368CF4BC35AA1984ED6C4410E333663B350C0AE00D0355DBE740BE` | p. 4 M2/Assump. 4.2; p. 8 Thm. 6.2; p. 16 Def. C.4; p. 28 Thm. J.8 | Current v2 verified. It reaches adversarial decision sets with bounded GLM records and `a_{-t}` JDP, but retains a `sqrt(T/epsilon)`-type privacy correction. |

All five documents were read in full. Key definition pages were visually
rendered after text extraction. The output discrepancy is explicit:

- JF-M1/JF-M2/JF-M3: only actions after round `t`;
- JF-M4/JF-M5: all actions except the action at round `t`.

The previous B1 ledger treated these as matching. This phase does not alter
that historical file; it records the corrected theorem-interface fact here.

## 2. Carry-forward adjacent full text

| ID | Full text | PDF SHA-256 | Use in this phase |
|---|---|---|---|
| JF-C1 | Saptarshi Roy, Sunrit Chakraborty and Debabrota Basu, *FLIPHAT: Joint Differential Privacy for High Dimensional Linear Bandits*, AISTATS/PMLR 258 (2025) | `6217E38894FF340D2184667A0306E22D1474F9D19A117ABF007D07A0382FBCE2` | Previously acquired primary full text, re-used only as an adjacent collision check. Its sparse stochastic model and extra distributional assumptions do not type either dense adversarial fork. |

Supplemental full texts newly added in this phase: `0/12`. This is deliberate:
both forks fail the first source-typing gate after the mandatory baseline is
read, and the sequential protocol forbids spending later collision gates to
repair a dead fork. The carry-forward JF-C1 does not consume a new-full-text
slot.

## 3. Targeted query log

After protocol freeze, targeted searches covered:

- `adversarial context joint differential privacy linear contextual bandit`;
- `T-independent privacy regret contextual bandit joint DP`;
- `adaptive contexts joint differential privacy bandit lower bound`;
- `private online linear regression adversarial contexts continual observation`;
- `low switching joint-DP contextual bandit`;
- `private confidence sequence linear bandit`.

The searches recovered the mandatory/current sources above and adjacent
shuffle, federated, local-DP, fixed-linear-bandit and stochastic-decision
papers. No additional result was promoted to full-text terminal evidence after
Gate 1 failed. Search non-hit is not a novelty or non-collision certificate.

## 4. Source-level conclusions

1. The official source does not uniquely define a finite minimax quantity.
2. The official/ancestor future-only output is not the modern `a_{-t}` output.
3. Chen resolves the desired horizon exponent only with i.i.d. contexts.
4. Sarmasarkar reaches adversarial contexts but not the desired horizon
   exponent and changes boundedness/output conventions.
5. He does not supply the FL nonstationary embedding.
6. No audited source converts one proposed central lemma into either
   source-exact main theorem because the source-to-normalized-model edge is
   undefined.

No novelty claim is made.
