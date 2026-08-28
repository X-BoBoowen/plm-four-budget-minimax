# Frozen Source Card Batch

This batch contains the sole qualified lead obtained under the frozen source
and full-text budgets. It is a conjectural intake object, not a theorem,
novelty claim, Idea, Program, or scientific-credit allocation. No G1--G9
judgment appears in this file.

## R3C-01

### 1. Card ID and acquisition type

- **Card ID:** `R3C-01`.
- **Acquisition type:** exact residual extracted from a successfully read
  primary theorem and its source-verified experiments.
- **Qualified lead:** `QL01` — quantitative endogenous burn-in for
  arbitrary-constant-rate REINFORCE.

### 2. Primary source(s) and theorem/phenomenon locator

Samuel Robertson, Thang D. Chu, Bo Dai, Dale Schuurmans, Csaba Szepesvári,
and Jincheng Mei, “REINFORCE Converges to Optimal Policies with Any Learning
Rate,” NeurIPS 2025. Primary locators: Algorithm 1; Lemma 4.1; Lemma 5.1;
Theorem 5.2; Theorems E.1--E.3; Figures 3--4 and the additional experiments.
Official page:
https://papers.neurips.cc/paper_files/paper/2025/hash/17a84369cf6e2803101294b5d74dd92c-Abstract-Conference.html

### 3. Native ML problem and importance

The native problem is model-free, on-policy, tabular finite-horizon
reinforcement learning with the unmodified episodic REINFORCE update and a
constant softmax learning rate. The source proves almost-sure optimal-policy
convergence for every constant learning rate in its formal regime, but its
rate statement starts only after an unspecified sufficiently large random
burn-in. Making that burn-in parameter-explicit would convert an asymptotic
guarantee for a canonical learner into a finite-sample one and would test the
source's observed learning-rate/variance tradeoff.

### 4. Learner/model input and access

At episode `t`, the learner receives only its sampled trajectory
`(S_{t,1},A_{t,1},R_{t,1},...,S_{t,H},A_{t,H},R_{t,H})`, the horizon and the
finite tabular state/action indexing. It uses the source's stage-indexed
softmax policy and return-to-go REINFORCE update with a fixed declared
learning rate `eta`. It has no generative model, simulator reset to an
arbitrary state, transition query, reward query, planning oracle, occupancy
oracle, or optimal-policy oracle.

### 5. Explicitly unavailable information

The learner is not given transition probabilities, reward means, reachability
probabilities, state occupancies, action gaps, `Q*`, `V*`, an optimal policy,
the source's random stopping times, future trajectories, or a certificate that
a state-action pair is reachable. These may occur only as instance parameters
in a theorem bound, never as algorithmic inputs.

### 6. Native class and nonemptiness witness

Let `M(H,S,A,R,p_*,Delta_*)` be the finite, stage-indexed tabular MDPs with
`H>=1`, at most `S>=1` states per stage, `A>=2` actions, rewards in `[0,R]`,
and a fixed initial-state distribution. Every state called reachable has a
positive probability of being reached under at least one action sequence.
For the quantitative schema, every reachable state has a unique optimal
action; `Delta_*>0` is the minimum nonzero optimal `Q*` gap. Every positive
transition probability is at least `p_*>0`. The class is nonempty: a one-state,
one-stage, two-action Bernoulli bandit with means `3/4` and `1/4` belongs to it
with `H=S=1`, `A=2`, `R=1`, and `Delta_*=1/2` (the transition predicate is
vacuous).

### 7. All parameter predicates and dependency formulas

The frozen parameters are

`H,S in N`, `A in N` with `A>=2`, `R>0`, `eta>0`,
`delta in (0,1/4]`, `p_* in (0,1]`, `Delta_* in (0,RH]`, and finite initial
logits with `L_0=max_{h,s,a}|theta_1(h,s,a)|`.

Define the deterministic candidate burn-in envelope

`B_R3 = ceil(2^12 H^6 S^2 A^2 p_*^(-2H) Delta_*^(-4)
             (1+R+L_0)^2 exp(16 eta H R) log(4HSA/delta))`.

The dependence is instance-level: the learner need not know `p_*` or
`Delta_*`. No `eta->0`, `T->infinity`, or unspecified stopping-time endpoint
is permitted in the target statement.

### 8. Exact source theorem/phenomenon quantifiers

For a finite-horizon tabular MDP with bounded rewards, the source's softmax
REINFORCE algorithm, and any constant learning rate in the source's formal
constant-rate regime: Lemma 4.1 proves every arm is sampled infinitely often
in the stationary bandit case; Lemma 5.1 lifts infinite visitation to every
reachable state-action pair; Theorem 5.2 gives almost-sure convergence to an
optimal policy. Theorem E.3 gives `O(log T/T)` average suboptimality after a
sufficiently large random time but does not provide a parameter-explicit
high-probability bound for that time. The experiments compare constant rates
and display an environment-dependent performance bowl and high variance at
large rates.

### 9. Exact conclusion metric

The paper consequence is measured by the high-probability episodic average
suboptimality

`Reg_avg(T) = (1/T) sum_{t=1}^T [V_1^*(rho)-V_1^{pi_t}(rho)]`,

where `rho` is the fixed initial distribution. The central intermediate metric
is the deterministic `(1-delta)` quantile of the first episode after which the
source's stagewise action ordering and predictable visitation lower bounds
both hold at every reachable state-action pair.

### 10. Source-verified natural ML witness

The source evaluates the same unmodified learner on ChainMDP, DeepSea, and
CartPole. Its additional experiments show that moderate constant rates can be
much faster than small ones, excessively large rates can have high variance,
and the best tested rate changes across environments. This is a native
learning-rate/burn-in phenomenon, not a project-constructed smooth toy loss.

### 11. Exact unresolved central lemma — `UNPROVED`

`UNPROVED — Quantitative endogenous-exploration lemma.` For every
`M in M(H,S,A,R,p_*,Delta_*)`, every fixed `eta>0`, every finite initialization,
and every `delta in (0,1/4]`, there is a source-compatible stagewise
exponential log-odds potential whose predictable drift and conditional
quadratic variation imply, with probability at least `1-delta`, that the
source's Appendix-E “sufficiently large” time is at most `B_R3` as defined in
Field 7. The potential and the implication must use only the sampled
REINFORCE filtration; its constants must be uniform over the stated class and
must not assume an occupancy, gap, transition, or planning oracle.

This is one falsifiable statement: the specified uniform bound `B_R3`, not the
weaker fact that some finite random time exists.

### 12. Dependency path to paper consequence

The proposed path is: the quantitative endogenous-exploration lemma gives a
deterministic high-probability replacement for the source's unquantified
stopping times; the source's nonstationary-bandit reduction and backward
induction then apply after that time; its Appendix-E averaging argument yields
an explicit finite-sample average-suboptimality theorem. No change to the
learner is part of the path.

### 13. Aspirational positive theorem schema — `UNPROVED / NOT NOVELTY-AUDITED`

`UNPROVED / NOT NOVELTY-AUDITED.` There are universal numerical constants
`c_1,c_2` such that, for every instance and parameter tuple in Fields 6--7 and
every `T>=B_R3`, unmodified constant-rate REINFORCE satisfies

`P(Reg_avg(T) <= c_1 H R B_R3/T
                    + c_2 H^3 R^2 S A Delta_*^(-2)
                      log(4HSA T/delta) log(eT/B_R3)/T) >= 1-delta`.

The intended interpretation is an explicit (possibly conservative) transient
law across `eta`, not a claim that the displayed dependence is sharp.

### 14. One-sentence Area Chair contribution

The target would turn the first arbitrary-constant-learning-rate convergence
theorem for tabular REINFORCE into a parameter-explicit finite-sample guarantee
by identifying and controlling the endogenous exploration transient that the
existing proof leaves as an unspecified stopping time.

### 15. Single nonstandard bridge

The single proposed nonstandard bridge is a uniform, high-probability
quantitative endogenous-exploration bound for the self-reinforcing softmax
trajectory process at arbitrary constant `eta`; it must simultaneously
control vanishing action probabilities and the nonstationary downstream
returns created by later stages.

### 16. Source-backed/routine remaining obligations

Conditional on Field 11, the source already supplies the stationary-bandit
visitation mechanism, the nonstationary-bandit reduction, the qualitative
finite-horizon backward induction, almost-sure policy convergence, and the
post-burn-in average-rate argument. Standard bounded-increment martingale
concentration and finite unions over `HSA` may instantiate confidence levels.
The proposed project may not count a new representation theorem, occupancy
estimator, planner, or alternative RL algorithm as routine.

### 17. Dimension/geometry escalation audit

The falsifier may begin in a two-action scalar log-odds coordinate, while the
target class is multi-action and multi-stage. The source supplies the
qualitative bandit-to-MDP induction, but it does not supply its uniform
finite-time version. Accordingly, any need for a separate multi-action
potential, a new quantitative reachability theorem, or a second uniformity
argument would be a dimension/geometry escalation rather than a routine
detail; the Card makes no claim that this risk has been cleared.

### 18. Bounded falsifier object

Freeze the following family for design audit: a two-stage, two-action tabular
MDP with one initial state, a transition of probability `p in {1/2,1}` to a
terminal decision state, terminal Bernoulli rewards with means
`(3/4,1/4)`, zero rewards elsewhere, equal initial logits, and
`eta in {1/8,1,8}`. For any proposed statewise drift inequality used to prove
Field 11, an exact rational history tree through depth `N<=12`, with symbolic
factors `exp(eta q)` retained rather than rounded, is the bounded object. This
is a design specification only; no tree is constructed or evaluated here.

### 19. Independent positive and negative falsifier certificates

- **Positive certificate:** a finite-reduction proof that the frozen one-step
  conditional drift and variation inequalities reduce to a stated finite list
  of symbolic inequalities on every history node through `N<=12`, followed by
  exact symbolic signs or certified rational enclosures proving every item.
- **Negative certificate:** one fully specified history node of positive exact
  probability, together with certified enclosures for all exponential terms,
  at which a frozen necessary drift or variation inequality used by Field 11
  has the wrong sign or exceeds its stated constant.

Timeout, a missing witness, an uncertified floating-point sign, or failure to
enumerate the tree is neither certificate.

### 20. Why the falsifier directly kills the lemma

Field 11 requires its source-compatible potential inequality uniformly over
every instance, fixed rate, and reachable filtration history in the declared
class. The object in Field 18 is a member of that class. A certified
positive-probability node violating a necessary frozen inequality therefore
falsifies that proposed mechanism; changing the potential or constants after
the violation would be a new Card, not a repair.

### 21. Strongest counterexample/failure route

At large `eta`, a rare high return after a suboptimal action can create a
large adverse softmax jump even when the conditional policy-gradient direction
is correct. Combined with a rare transition, the exponential waiting-time and
variance costs may exceed the single-exponential-in-`eta` and
`p_*^(-2H)` envelope in Field 7. A second failure route is that the source's
qualitative backward induction may not admit a uniform finite-time induction
without a separate multi-stage bridge.

### 22. Nearest theorem lineage and collision fields

The nearest primary theorem is Robertson et al. (NeurIPS 2025), especially
Theorem E.3 and its cited stochastic-gradient-bandit ancestors. Collision must
compare against finite-time analyses of tabular softmax REINFORCE/policy
gradient at constant step size, arbitrary-rate stochastic gradient bandits,
quantitative exploration or burn-in bounds, and high-probability average
suboptimality. Required fields are native trajectory access, finite-horizon
class, whether the update is unmodified REINFORCE, learning-rate quantifier,
gap/reachability parameters, deterministic versus random burn-in, probability
quantifier, and conclusion metric.

### 23. Paper-floor contribution stack before schedule/family choice

Before choosing any hostile instance family or learning-rate schedule, the
putative paper stack is: (i) a parameter-explicit endogenous-exploration
theorem for the canonical unmodified learner; (ii) an explicit high-probability
finite-sample corollary replacing the source's unspecified transient; and
(iii) a structural explanation of the observed constant-rate speed/variance
tradeoff. The positive result does not depend on inventing a special schedule,
gauge, polynomial, or adversarial family.

### 24. G1--G9 kill conditions and evidence confidence

Kill at the first occurrence of any of the following: incomplete native
quantifiers or a hidden oracle (`G1`); loss of the source's natural witness
(`G2`); a merely constant-level or appendix-only consequence (`G3`); a second
nonstandard bridge in quantitative backward induction (`G4`); an unresolved
multi-action/multi-stage escalation (`G6`); a paper floor that appears only
after choosing the falsifier family (`G8`); a direct/equivalent/standard-
reduction theorem collision (`G7`); inability to freeze one finite necessary
inequality whose violation directly kills Field 11 (`G5`); or any budget,
freeze, no-refill, or authorization breach (`G9`). Evidence confidence is
**moderate** for the source theorem and natural witness, **low-to-moderate** for
single-bridge lift, **low** for the displayed `B_R3` dependence, and
**unestablished** for novelty.
