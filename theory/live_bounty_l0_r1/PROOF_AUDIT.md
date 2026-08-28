# LIVE-BOUNTY-L0-R1 proof audit

Controlling verdict: `REPAIR FAILED`.

## Required edge cases

| Case | Audit |
|---|---|
| \(m_0=0\) | the original count branch disappears, but the cited outer algorithm is still not defined/certified on every length; no general repair follows |
| \(m_0=1\) | the exact empty-versus-one boundary is exposed; the generic counterexample violates every finite-\(\varepsilon\), \(\delta<1/2\) claim |
| empty block | always occurs with positive probability in many product distributions; Yan Algorithm 2 gives no empty-input output law |
| substitution within one block | would be delete then insert with \((2\varepsilon_0,(1+e^{\varepsilon_0})\delta_0)\), conditional on missing add/remove premise |
| record moves from block \(a\) to \(b\) | two block coordinates change; the delete-then-insert full-data path is valid conditionally, while “only one block changed” is false for the direct substitution |
| branch boundary | explicit sizes \(m_0-1,m_0\) and event probabilities \(0,1/2\) certify the generic implication failure |
| \(\delta=0\) | cited approximate-private theorems assume \(\delta>0\); no pure-DP fallback is allowed |
| \(\delta>0\) | \(\delta_k=2^{-k^2}>0\) is source-admissible, but does not cure adjacency |
| random block counts | binomial/multinomial; conditional block observations are i.i.d.; the learner must still work for every realized count |
| arbitrary input length | absent for the audited outer learner; fatal |
| group privacy | exact additive term is \((1+e^{\varepsilon_0})\delta_0\), not \(2\delta_0\) |
| noncircular \(n_k\) | counterfactual formula depends only on \(k\) and a universal source constant |
| \(\log^*N_k\) | for \(N_k=2^{2^k}\), \(\log^*N_k=2+\log^*k+O(1)\), not \(\Theta(k)\) |
| LB2 scope | one decomposable family never resolves or exhausts the full LB2 open problem |

## Logic audit

1. The R1 counterexample proves that DP of the called branch alone is
   insufficient; it does not prove that the concrete threshold learner leaks.
2. The source audit proves a missing theorem/interface, not impossibility of an
   all-length threshold learner.
3. Failure to certify a repair is enough for Terminal B under the frozen
   protocol; a counterexample to every conceivable repair is not required.
4. The conditional Chernoff and union-bound calculations remain mathematically
   correct but cannot be promoted to a private PAC theorem.
5. No test result is used as privacy evidence.

## Evidence labels

- branch counterexample and group constants: `EXACT PROOF`;
- conditional light/heavy and asymptotic algebra: `EXACT CONDITIONAL
  CALCULATION`;
- four small combinatorial tests: `CERTIFIED FINITE — NON-PRIVACY`;
- corrected product theorem: `WITHDRAWN / NOT PROVED`.

