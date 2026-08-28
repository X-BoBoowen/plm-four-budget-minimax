# P1 Lemma Ledger

| ID | Statement | Dependencies | Status | Failure consequence |
|---|---|---|---|---|
| L1 | The finite Walsh classes are measurable, bounded, public, and `n`-dependent with fixed `d=1`. | source `H_n` definition | proved | Core illegal |
| L2 | `F_mu in H_n(rho,0)` under the source's intended zero-boundary convention. | L1; singleton `G_mu` | proved with explicit convention | literal-source ambiguity must be disclosed |
| L3 | `F_pi in H_n(0,rho)` for the full difference class and every `r>=rho`. | L1; conditional finite-maximum inequality; ceiling bound | proved | Core illegal |
| L4 | Every null/alternative component is a bounded PLM law with common constant `v>=1/3`. | binary conditional law; Walsh square-one | proved | Core illegal |
| L5 | Component targets are `0` and `Delta`, and `beta+pi mu=Delta` under both labels. | frozen parameter identities | proved exactly | no separation or dangerous channel term |
| L6 | The likelihood ratio relative to `Q_Delta` has one centered Walsh channel. | L4--L5 | proved exactly | second moment wrong |
| L7 | `K(b,b')=[gamma^2+bb'-Delta gamma(b+b')]/(1-Delta^2)`. | four-cell sum | proved exactly twice | second moment wrong |
| L8 | `K_0<=2rho^2` and `K_1=gamma^2`. | L7; `rho<=1/4` | proved | divergence exponent wrong |
| L9 | `chi^2=(H_N(K_z)-1)/p`. | L6--L8; all `4p^2` pairs | proved by LR and Gram routes | Core divergence fails |
| L10 | Both mixture chi-squares vanish at the registered exponents and `TV<1/2`. | L9; lower direction of `ceil` | proved | Le Cam constant fails |
| L11 | Threshold testing yields expected absolute risk at least `Delta(1-TV)/4`. | elementary testing identity | proved | risk conversion fails |
| L12 | The Bayes bound embeds into `sup_F inf_estimator sup_P` with public class access. | L1--L4; L11 | proved | minimax theorem fails |
| L13 | Gu et al. Theorem A.1 supplies the matching upper on the identical face. | primary-source theorem | source-verified | rate-characterization label withheld if false |

No lemma uses a second hard family or a computational assumption.
