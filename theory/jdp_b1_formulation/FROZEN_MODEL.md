# JDP-B1-FORMULATION-A0 Frozen Source Model

Status: `SOURCE TRANSCRIPTION COMPLETE — MODEL NOT UNIQUELY CLOSABLE`  
Credit: `0`  
Controlling source: Azize--Basu (2024), pp. 1--4.

## 1. Page-exact source ledger

| Source | Exact locus used | What the locus fixes |
|---|---|---|
| Azize--Basu (2024) | p. 1, Eq. (1) | Context `c_t`, finite arm label in `[K]`, feature map, linear reward, conditionally 1-sub-Gaussian noise, and reduced decision set `A_t subset R^d`. |
| Azize--Basu (2024) | p. 2, Defs. 1--2 and Eq. (2) | Private round record `(A_t,r_t)`, one-round adjacency, **future-only** action output `(a_{t+1},...,a_T)`, and probability over policy randomness only. |
| Azize--Basu (2024) | p. 2, regret display and Q1--Q3 | Expected pseudo-regret and the adversarial-context question. |
| Azize--Basu (2024) | p. 4 | Shariff--Sheffet upper endpoint and He--Zhang--Zhang lower endpoint; private Gram estimation identified as the bottleneck. |
| Shariff--Sheffet (2018) | p. 2, Def. 1 | The ancestor definition is also **future-only**, not an `a_{-t}` definition. |
| Shariff--Sheffet (2018) | pp. 4--5, Assumptions 1--6; Thms. 5--6 | The cited upper analysis adds bounds `||x||<=L`, `|<theta*,x>|<=B`, `||theta*||<=S`, conditional sub-Gaussian noise, and, for privacy, `||x_t||^2+y_t^2<=tilde L^2`. |
| He--Zhang--Zhang (2022) | pp. 3--4, generic model and privacy clause; pp. 8--9, Prop. 4.3 | I.i.d. stochastic contexts, future-action JDP, and lower endpoint `Omega(sqrt(dT log K)+d/(epsilon+delta))` up to the paper's displayed logarithmic convention. |
| Chen--Li--Rakhlin--Simchi-Levi (current v2) | p. 4; p. 20, Def. 7; p. 23, Thm. 6.2 | I.i.d. contexts, bounded rewards/features, the **stronger/different** `a_{-t}` output, and a `T`-independent privacy term under stochastic contexts. |
| Sarmasarkar (2026v2) | p. 4, M2 and Assump. 4.2; p. 16, Def. C.4; pp. 8/28, Thms. 6.2/J.8 | Adversarial context sets, bounded GLM records, the `a_{-t}` output, and a `T`-growing privacy correction. |

The five mandatory PDFs were read in full. The cited definition pages were
also rendered and visually checked; the future-only versus `a_{-t}` difference
is present in the displayed mathematics and is not an extraction artifact.

## 2. Literal official interaction

For a horizon `T`, the official note explicitly gives:

1. a context `c_t` that “may be random or not”;
2. a finite arm label `a_t in [K]` and feature vector
   `psi(a_t,c_t) in R^d`; equivalently, a reduced decision set
   `A_t subset R^d` and a selected feature vector `a_t in A_t`;
3. reward
   `r_t=<theta*,a_t>+eta_t`, where `eta_t` is conditionally
   1-sub-Gaussian given the past, the current decision set and selected action;
4. bandit feedback: only the reward of the selected vector is observed;
5. expected pseudo-regret
   `E[sum_t max_{a in A_t}<theta*,a-a_t>]`.

For a contextual realization of the reduced model, `A_t` has at most `K`
feature vectors. The note does not state that every arbitrary reduced decision
set has exactly `K` elements.

## 3. Literal private record, adjacency and output

The official dataset is

`S=((A_1,r_1),...,(A_T,r_T))`.

Two datasets are `t`-neighbours when all records except `(A_t,r_t)` agree.
The protected output is only

`(a_{t+1},...,a_T)`.

Thus literal source JDP requires, for every measurable future-action event
`E_{>t}`,

`Pr_pi(pi(S) in E_{>t}) <= exp(epsilon) Pr_pi(pi(S') in E_{>t})+delta`,

where the source says that the displayed probability accounts only for policy
randomness. It does **not** protect `(a_1,...,a_{t-1})` jointly with the future
transcript. Chen Def. 7 and Sarmasarkar Def. C.4 instead protect `a_{-t}`. The
two formulations coincide for some transcript-DP constructions, but they are
not equivalent definitions for an arbitrary causal algorithm with shared
randomness.

This corrects the scientific interpretation of the earlier B1 ledger and
exposes a material error in frozen protocol clause 2.4. The protocol is not
edited: its immutability is preserved, and the discrepancy is treated as a
Gate-1 observation rather than a result-driven amendment.

## 4. Adversary quantifier

The prose says “arbitrary” and “adversarial” contexts but does not say
“oblivious”, “non-anticipating”, or “adaptive”. Definitions 1--2 take a complete
fixed sequence `S` as input and put probability only over the policy. That
formal map directly types exogenous sequences selected before policy
randomness. It does not define neighboring *causal adversary strategies* whose
later contexts depend on public actions.

Consequently:

- `oblivious/exogenous sequence` is supported by the formal dataset map;
- `context depending on public action history` requires a different
  interactive adjacency definition and is not source-typed;
- the prose alone does not authorize silently strengthening the theorem to an
  adaptive adversary.

The formulation audit therefore records the adversary as
`FORMALLY EXOGENOUS; PROSE DOES NOT UNIQUELY NAME THE ADVERSARY CLASS`.

## 5. Missing scale and parameter quantifiers

The controlling note does **not** state:

- a bound on `||theta*||`;
- a bound on `sup_{a in A_t}||a||`;
- a bound on realized rewards;
- a finite sensitivity or clipping rule for the private record;
- ranges for `epsilon`, `delta`, `d`, `K`, and `T` beyond their informal roles;
- whether the expected-regret expectation includes reward noise as well as
  policy randomness;
- whether `delta=0` is included in the requested upper theorem.

These omissions are material. Shariff--Sheffet's cited private upper theorem
uses its separate Assumption 6, which bounds the realized joint
action--reward row. Chen and Sarmasarkar also use bounded-record models. A
conditionally sub-Gaussian reward is not globally bounded and has infinite
global sensitivity unless a clipping/robustification rule is supplied.

## 6. Attempted literal minimax definition and divergence

The only literal candidate is

`R^src_JDP(T,d,K,epsilon,delta)`

`= inf_{pi in Pi^future_{epsilon,delta}} sup_{theta in R^d, A_{1:T}, P_eta}`

`    E_{pi,P_eta}[sum_{t=1}^T max_{a in A_t}<theta,a-a_t>]`,

where each `A_t` is a finite contextual decision set of size at most `K`, the
noise is conditionally 1-sub-Gaussian, and `Pi^future` uses the official
future-only output.

This value is infinite already at `T=1,d=1,K=2`. Let
`A_1={-M,+M}`, use zero noise, and consider `theta in {-1,+1}`. If the learner
chooses `+M` with probability `p`, one of the two parameters gives expected
regret `2M max{p,1-p}>=M`. Taking `M` to infinity proves that the displayed
inf--sup is infinite. Bounding actions but not `theta`, or vice versa, leaves
the same scale failure.

At `T=1` future-only JDP is vacuous, so privacy cannot repair this divergence.

## 7. Regret endpoints, carefully typed

Azize--Basu report, under the normalizations inherited by the cited papers,

- upper:
  `O(d sqrt(T) log T + d^(3/4) sqrt(T log(1/delta))/sqrt(epsilon))`;
- lower:
  `Omega(sqrt(dT log K)+d/(epsilon+delta))`.

These are literature endpoints, not a complete definition of the missing
normalization. Shariff--Sheffet's upper is future-only JDP but requires its
boundedness assumptions. He Prop. 4.3 is a stochastic-context lower with
future-only JDP. Chen Thm. 6.2 gives a `T`-independent privacy term only for
i.i.d. contexts and its `a_{-t}` definition. Sarmasarkar Thm. J.8 reaches
adversarial contexts but uses bounded GLM records, `a_{-t}` JDP, and retains a
`T`-growing privacy correction.

The official note does not state a single exact nonprivate theorem with all
`d,K,T` quantifiers that can be inserted as a black-box baseline without
adding those normalizations.

## 8. Frozen-model verdict

No finite, complete `R^*_JDP(T,d,K,epsilon,delta)` can be frozen from the
controlling source alone. A usable completion must at least choose:

1. action and parameter norm scales;
2. a bounded-reward or clipping/robustification interface;
3. future-only versus `a_{-t}` JDP;
4. exogenous versus interactive adversarial contexts;
5. privacy and failure-probability ranges.

Each choice is theorem-relevant. Making it would be a new model specification,
not transcription. Hence both FU and FL fail fatal Gate 1 on the authorized
“source-exact” requirement. The conditional cards that follow are diagnostic
only and receive no selection or novelty credit.
