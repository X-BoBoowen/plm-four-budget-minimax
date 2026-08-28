# Provisional headline story dossier

This is not manuscript prose.

## One-page story

Existing structure-agnostic theory shows that black-box nuisance errors propagate nontrivially into semiparametric targets, and recent PLM results supply shared-scale matching laws and powerful calibration/editing upper bounds. In the bounded public-class model, the assembled result characterizes the full four-budget minimax risk: under strict variance slack it is
\(n^{-1/2}+AB+M+O+P\), while at envelope saturation it collapses to the parametric rate because the treatment mechanism is identified. The scientific message is that learner errors interact directionally—outcome approximation with treatment stochastic error and vice versa—and that these interactions require variance slack.

## Paper-floor questions

1. **Why is black-box error propagation an ML problem?** Modern pipelines learn nuisance regressions with interchangeable ML modules. The theorem asks what target accuracy is information-theoretically possible from only public class/radius guarantees, independent of any particular regression architecture.

2. **Why four budgets?** One shared stochastic number erases which learner supplies randomness and which target-side approximation it can couple with. Independent \((a,s,b,t)\) reveal distinct directional bottlenecks.

3. **Do O/P create new regimes?** Yes. With \(b=s=0\), \(a=t=r\), O is \(r^2\) while the closest lower's interaction is \(r^3\). The symmetric ray isolates P. Thus the difference is not constant-factor bookkeeping.

4. **Is saturation surprising?** The equality case is special, but the consequence is structural: an apparently harder nuisance problem disappears because conditional variance reaches the bounded residual envelope and forces \(\pi=0\). The story must call it an envelope-induced identification boundary, not a universal natural-law phase transition.

5. **Design principle/impossibility boundary.** Rate claims based on one aggregate nuisance error can be misleading; evaluation should retain learner direction and distinguish variance slack from saturation. Without slack, interaction lower bounds cannot be extrapolated.

6. **Response to “Gu plus two terms.”** Gu/TAME are the closest and must receive prominent credit. But the two terms are necessary, direction-specific, and rate-dominating on explicit legal rays; each needs a native exact-variance lower witness. Their addition changes the minimax regimes and closes a nonmatching bracket.

7. **Response to “statistics, not ICLR.”** The object is the optimal composition of two black-box ML learners inside a target-estimation pipeline. It gives an architecture-independent limit and a concrete lesson about error reporting and learner selection, a core learning-theoretic question.

8. **Is M1/Borel too formal?** It is a clean information-theoretic interface, but it limits the claim. The paper must explain it early, avoid efficiency language, and show how ordinary countable computational classes fit it.

9. **Do assumptions destroy meaning?** Bounded envelopes, known budgets and exact conditional-variance control are strong. They isolate the four-budget law and phase boundary; the theorem should be presented as a sharp controlled model, not a turnkey practical guarantee.

10. **Minimal synthetic illustration (design only).** Plot three budget rays on log-log axes: O-dominant, P-dominant, and common-stochastic. Overlay \(q+AB+M\) and \(q+X\), then add an I-to-S panel showing shrinking interior lower constants and the exact parametric S law. Use analytic curves only; no performance experiment is required.

## Area-Chair sentence

“The work turns a recent nonmatching black-box PLM theory into a sharp four-budget characterization, identifies two direction-specific error interactions that can dominate previous lower guarantees, and explains their disappearance at an envelope-induced variance-saturation boundary.”

