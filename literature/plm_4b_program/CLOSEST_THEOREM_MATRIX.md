# Closest-Theorem Collision Matrix

Audit cutoff: `2026-08-14`.

| Our result | Closest primary result | Exact mathematical difference | Routine derivation possible? | Importance of difference | Collision verdict |
|---|---|---|---|---|---|
| Full M1 law `q+AB+M+O+P` | Gu et al. 2026, Appendix Theorem A.1 | Same native four-budget expected-L1 minimax problem, but source gives lower `q+AB+M` and upper `q+min{A,D}`; it omits O and P | **No.** The source itself labels the bracket non-matching; adding O/P requires new lower families and a global algebra/upper closure | Converts an explicit open bracket into a matching phase characterization; polynomial gaps occur on O/P rays | **No full collision; direct source for model and anchored terms** |
| M1 global O/R upper `q+X` | Gu 2026 TAME Theorem 3.1 and Corollary 3.2 | TAME gives branchwise oracle inequalities and asymptotic `q+W+o(q)` under consistency, not the same global finite-sample M1 outer-minimax theorem | Much of the **rate architecture is routine/near-direct**; the publication story cannot claim O/R editing as new | Upper completion is necessary for correctness but offers little independent novelty | **Upper near-collision; novelty credit zero for architecture** |
| O lower `t(a wedge t)` | JMS 2025 Theorem 3.1; JS 2026 Theorem 6.1 | Prior lower bounds use fixed anchored nuisance L2 radii. `t` here is a public class stochastic-complexity budget, while `a` is class approximation; native estimator sees the class/tuples, not an anchor plus radius | **No.** Direct substitution would conflate stochastic class capacity with truth-neighborhood radius and skip HCS membership, common public class, and observational mixture certificates | The minimum and its saturation exponent are the missing information-theoretic mechanism | **Adjacent method/product lower; no routine collision** |
| P lower `s(b wedge s)` | JMS 2025 Theorem 3.1 with roles informally exchanged | Besides the interface mismatch, binary treatment residual variance makes the propensity perturbation one-sided; K2 needs a separate safety contraction and Gram calculation | **No.** Word exchange is not a theorem and does not verify legality or variance | Establishes a second orientation rather than gaining it for free from symmetry | **No direct/routine collision** |
| Unified lower `q+AB+M+O+P` | Gu A.1 lower plus anchored fuzzy theorems | Prior statements constrain different minimax interfaces; they do not state O/P for the same outer class-pair problem | **No.** A new legal hard class for each orientation is required before max-to-sum combination | Supplies the lower half of the matching four-budget characterization | **No direct/routine collision** |
| Structural equivalence `V~X`, `W~X` | Gu A.1 source candidates and TAME two-branch rate | Prior papers display candidates, but not the complete `X` because O/P were absent as lower mechanisms | Algebra from the candidates to an already-known X would be routine; identifying/proving X is not | Organizes the phase diagram and simple selector; algebra alone is not paper novelty | **Partial algebraic overlap; no standalone novelty claim** |
| One-class/unlearnable-propensity faces | Gu et al. Theorem 3.1; TAME Cor. 2.2/Prop. 2.3 | Those faces already have matching `q+a+s^2` or `q+ab+r^2` laws | **Yes** on those restricted faces | They validate boundary consistency but cannot support a new claim | **Direct subexperiment collision; explicitly ceded** |
| Source/anchored `q+AB+M` | Gu et al. Appendix Theorem A.1 | Identical order in the same experiment | **Yes** | Essential inherited input only | **Direct collision; no novelty credit** |
| M1 separability/measurability convention | standard empirical-process measurable-separability practice | Program states the convention explicitly and constructs Borel approximate optimizers | Not a scientific novelty claim | Prevents an ill-posed arbitrary-class statement without changing intended ML classes | **Scope convention, not a contribution collision** |

## Combination audit

No inspected chain of published theorems yields the complete result using only
constant algebra, relabeling, or direct substitution:

1. Gu A.1 supplies `q+AB+M`, not O/P.
2. TAME supplies the relevant upper architecture, not the missing lower laws.
3. Anchored fuzzy theorems supply a method and total-radius products, but not
   HCS class-capacity membership in the Appendix outer-class minimax problem.
4. Converting those radii into `t(a wedge t)` and `s(b wedge s)` is exactly the
   nonstandard hard-family step, including the P variance-safety obligation.

Therefore the full characterization is not a routine corollary of the
closest set of sources. This is a bounded collision verdict, not a claim of
being first.

