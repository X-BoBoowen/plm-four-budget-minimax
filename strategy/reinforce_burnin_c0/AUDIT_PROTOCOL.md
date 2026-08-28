# RBF-C0 Audit Protocol

## 1. Authority, status, and pre-full-text freeze

- PI decision: `ACCEPT R3-S3 INTAKE ZERO-SURVIVOR TERMINAL`.
- Audit authority: `RBF-C0 — REINFORCE BURN-IN TERMINAL LINEAGE AND
  PARAMETER-SANITY AUDIT`.
- Freeze time: `2026-08-11T16:56:39.0635793+08:00`.
- Status: `FROZEN BEFORE ANY RBF-C0 NETWORK QUERY OR NEW FULL-TEXT OPEN`.
- Authority attachment SHA-256:
  `A78F1A9C2380660B15C2ECC1AFBBB27156643826345309136633218CA90A7264`.
- Observation state: the closed R3 intake, its source ledger, its successfully
  read Robertson evidence, and the project authorities are known; no RBF-C0
  query, retrieval route, new full-text success/failure, lineage judgment,
  parameter-sanity result, bridge result, paper-floor result, or terminal has
  been observed.

`R3C-01` remains permanently closed. This protocol creates an independent
read-only scientific audit and cannot amend, revive, or supplement that Card.
Its SHA-256 is recorded in `DECISION_LOG.md` before the first RBF-C0 query.

## 2. Frozen audit object

### Residual A — scientific question

For trajectory-only, unmodified, finite-horizon tabular softmax REINFORCE and
every fixed constant learning rate `eta>0`, does there exist a legal explicit
high-probability quantile bound

`B(H,S,A,R,eta,p_*,Delta_*,L_init,delta)`

for the random stopping/burn-in time used by Robertson et al., sufficient to
yield a parameter-explicit finite-sample law? The bound is a theorem parameter
and need not be known to the learner. “Exists” alone is insufficient: the
audit asks whether a distinct, one-bridge, mechanism-level paper scope remains.

### Residual B — dead frozen schema

The immutable R3 schema is

`B_R3 = ceil(2^12 H^6 S^2 A^2 p_*^(-2H) Delta_*^(-4)
             (1+R+L_0)^2 exp(16 eta H R) log(4HSA/delta))`.

It cannot be changed, repaired, given an added `eta^(-1)` term, or replaced by
a new theorem. Its validity is adjudicated separately from Residual A.

## 3. Mandatory primary works

The audit must attempt full-text reconstruction, including relevant
appendices, for:

1. Robertson, Chu, Dai, Schuurmans, Szepesvári, and Mei, “REINFORCE
   Converges to Optimal Policies with Any Learning Rate,” NeurIPS 2025.
2. Klein, Weissmann, and Döring, “Beyond Stationarity: Convergence Analysis
   of Stochastic Softmax Policy Gradient Methods.”
3. Labbi, Tiapkin, Mangold, and Moulines, “Beyond Softmax and Entropy:
   Convergence Rates of Policy Gradients with f-SoftArgmax Parameterization &
   Coupled Regularization,” ICLR 2026.
4. Mei, Xiao, Szepesvári, and Schuurmans, “On the Global Convergence Rates of
   Softmax Policy Gradient Methods,” ICML 2020.
5. Li, Wei, Chi, and Chen, “Softmax Policy Gradient Methods Can Take
   Exponential Time to Converge,” COLT 2021.
6. Lu, Meisami, Tewari, and Yan, “Towards Principled, Practical Policy
   Gradient for Bandits and Tabular MDPs,” RLC 2024.
7. Material stochastic-gradient-bandit, softmax-PG, and stopping-time
   ancestors explicitly used by Robertson et al.
8. Material forward citations of Robertson et al. visible on the execution
   date.

## 4. Frozen query strings

Exactly the following twelve semantic queries may be executed. Search-engine
syntax and an official-domain restriction may be adjusted without changing
semantics; exact-title locator retries are part of the same query.

- `Q01`: `"REINFORCE Converges to Optimal Policies with Any Learning Rate" Robertson full paper appendix`
- `Q02`: `"Beyond Stationarity: Convergence Analysis of Stochastic Softmax Policy Gradient Methods" full paper`
- `Q03`: `"Beyond Softmax and Entropy" "f-SoftArgmax" coupled regularization full paper`
- `Q04`: `"On the Global Convergence Rates of Softmax Policy Gradient Methods" full paper`
- `Q05`: `"Softmax Policy Gradient Methods Can Take Exponential Time to Converge" full paper`
- `Q06`: `"Towards Principled, Practical Policy Gradient for Bandits and Tabular MDPs" full paper`
- `Q07`: `Robertson REINFORCE arbitrary learning rate stochastic gradient bandit ancestor theorem`
- `Q08`: `Robertson REINFORCE nonstationary softmax bandit stopping time ancestor theorem`
- `Q09`: `"REINFORCE Converges to Optimal Policies with Any Learning Rate" cited by`
- `Q10`: `unmodified REINFORCE constant learning rate high probability finite sample burn-in tabular MDP`
- `Q11`: `stochastic softmax policy gradient arbitrary constant step size quantitative exploration burn-in`
- `Q12`: `finite-horizon tabular REINFORCE parameter explicit stopping time average suboptimality`

These queries cannot be broadened into a general RL frontier search.

## 5. Retrieval and successful-paper budget

- Successful independent primary full texts: at most `10`.
- Retrieval routes per paper: at most `2`.
- Route priority: official proceedings/journal/OpenReview first; corresponding
  author arXiv manuscript second.
- A failed URL, parser failure, access challenge, or oversized file is logged
  but does not consume the ten-success quota; it does consume one of that
  paper's two routes.
- Different versions of one paper count as one successful paper.
- An abstract, search snippet, citation index, blog, survey, or reference-list
  mention is locator evidence only.
- Once ten independent papers succeed, all new full-text retrieval stops.

## 6. Mandatory theorem-comparison fields

Every material full-text work is compared on:

1. MDP type: horizon and discounted/undiscounted status;
2. exact algorithm: update, baseline, batch, and regularization;
3. learner access: trajectory, generative/model access, or exact gradient;
4. learning-rate quantifier;
5. explicit/implicit/regularized/oracle exploration;
6. gap, reachability, occupancy, smoothness, and other assumptions;
7. deterministic/random/implicit/no burn-in;
8. almost-sure/expectation/high-probability quantifier;
9. policy, last-iterate, or average-gap conclusion;
10. parameter-explicit rate dependencies;
11. theorem/lemma/algorithm locator;
12. relation to Residual A: direct/equivalent/adjacent/incomparable;
13. relation to Residual B: covers/refutes/does not address.

A noncollision judgment requires field-level differences from primary full
text. Search non-hit has zero noncollision or novelty credit.

## 7. Frozen small-learning-rate sanity tests

Use the source's exact score-function update on `H=1`, one state, two actions,
equal finite initial logits, bounded deterministic or Bernoulli rewards, fixed
positive gap, and any fixed `eta>0`.

- `SE-1`: derive the exact two-logit update and a pathwise upper bound on one
  episode's logit-difference change as a function of `eta` and `R`.
- `SE-2`: use `pi_*(z)=1/(1+exp(-z))` to lower-bound the episode count needed
  to move the optimal-action probability from `1/2` to `3/4`.
- `SE-3`: inspect Robertson Appendix E and decide whether its stopping
  conditions entail a fixed policy-probability/value neighborhood and hence
  inherit an `Omega(eta^(-1))` transient on the minimal instance.
- `SE-4`: take the exact frozen `B_R3` limit as `eta->0` and compare it with
  `SE-2/SE-3` without changing a constant or exponent.
- `SE-5`: independently test the positive finite-sample schema: for arbitrary
  frozen universal `c_1,c_2`, choose a legal horizon `T(eta)` and determine
  whether pathwise slow logit movement contradicts its claimed
  high-probability average-gap upper bound.

Only elementary algebra, inequalities, and quantifier choices are permitted;
no enumeration, solver, experiment, or lower-bound program is authorized.

If `SE-4` or `SE-5` invalidates Residual B, record exactly:

`FROZEN B_R3 SCHEMA INVALID — SMALL-ETA QUANTIFIER FAILURE`.

This does not decide Residual A.

## 8. Frozen other-boundary sanity tests

Audit `eta->infinity`, `p_*->0`, `Delta_*->0`, `H->infinity`, initialization
logit range, deterministic rewards, the `H=1` bandit limit, and multi-stage
reachability. The dimensional template

`eta^(-1) + exp(C eta H R)`

may be used only to identify necessary two-sided behavior. It cannot be
reported as a theorem or a repaired schema.

## 9. One-bridge test

Separately classify:

1. stationary-bandit endogenous exploration;
2. nonstationary return process;
3. multi-action potential;
4. quantitative reachability;
5. finite-horizon backward induction;
6. post-burn-in average-rate conversion.

Allowed labels are `SOURCE QUANTITATIVE`, `SOURCE QUALITATIVE`, `STANDARD
CONCENTRATION`, and `NEW NONSTANDARD THEOREM`. Two independent items receiving
the last label force terminal 3, even if a paper places them in one section.

## 10. Paper-floor test

Residual A passes only if primary evidence supports all of the following:

1. more than replacing “sufficiently large” by an enormous constant;
2. a nontrivial learning-rate law rather than a monotone conservative bound;
3. a mechanism-level account of moderate-rate speed and large-rate variance;
4. an implication for algorithm design, parameter interpretation, or
   exploration theory;
5. an ICLR contribution surviving removal of stopping-time bookkeeping;
6. a distinction beyond interface wording from existing finite-time
   stochastic softmax-PG results.

Failure closes Residual A; uniqueness of the residual is irrelevant.

## 11. Falsifier-feasibility test

No tree may be designed or run. The audit asks whether a finite object could
logically kill (a) one arbitrarily chosen potential, (b) the exact lemma, or
(c) all proof routes. A depth-12 history tree is decisive only after a
necessary local inequality is immutable. Otherwise cheap direct
falsifiability is absent.

## 12. Terminals

Exactly one is legal:

1. `RBF-C0 BLOCKED — AUTHORITY OR EVIDENCE FAILURE`;
2. `RBF-C0 KILL — DIRECT OR EQUIVALENT COLLISION`;
3. `RBF-C0 KILL — RESIDUAL REQUIRES MULTIPLE INDEPENDENT BRIDGES`;
4. `RBF-C0 KILL — DISTINCT BUT BELOW ICLR PAPER FLOOR`;
5. `RBF-C0 PARK — CURRENT PRIMARY EVIDENCE INSUFFICIENT`;
6. `RBF-C0 PASS — DISTINCT ETA-DEPENDENT BURN-IN QUESTION ELIGIBLE FOR NEW FORMULATION DESIGN`.

Residual B receives a separate validity label and is never itself the global
terminal.

## 13. No-repair and authorization boundary

The audit may not alter `B_R3`, edit or revive `R3C-01`, generate a repaired
theorem, create a Source Card, design/execute a proof probe, construct a
counterexample beyond the frozen elementary calculation, enumerate, invoke a
solver, run an experiment, or create an Idea, Program, abstract, or paper.

No results-directed protocol amendment is permitted. A clerical amendment
must be append-only and state its time, reason, affected text, and observation
state. No terminal authorizes an automatic scientific continuation.
