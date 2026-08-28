# JDP-B1-FL — Conditional T-Growing Lower Formulation

Label: `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`  
Admission: `NOT SOURCE-ADMITTED — FATAL GATE 1 FAIL`  
Purpose: diagnostic card only; it is not an Idea or candidate theorem.

As in FU, the exact display below is conditional on the normalized completion
`C_norm` and is used only to make the possible lower program falsifiable.

## 1. Exact theorem statement

**Conditional target FL (`C_norm`; unproved).** There are universal constants
`c,C>0` such that for every integer `d>=4`, `K>=2`, privacy
`epsilon in (0,1]`, `delta in [0,epsilon/(100T)]`, and

`T>=C d^(3/2)/epsilon`,

every causal future-only `(epsilon,delta)`-JDP learner admits a parameter
`theta* in B_2^d(1)`, a deterministic decision-set sequence selected before
interaction with two actions per round in `B_2^d(1)`, and conditionally
1-sub-Gaussian rewards for which

`E[R_T] >= c min{T, d^(3/4) sqrt(T/epsilon)}`.

The deterministic sequence must belong to the finite nonstationary code family
in Field 13. The expectation is over learner randomness and reward noise.
Because the claim uses `K=2`, it embeds into every `K>=2` by duplicate
dominated actions.

## 2. All quantifiers

The order is

`exists c,C -> for all d,K,T,epsilon,delta -> for all future-JDP Alg`

`-> exists (U,v) in finite hard family -> expectation over Alg and noise`.

The context code `U` is fixed before algorithm randomness. No adaptive context
adversary is used.

## 3. Parameter regime

The regime is nonempty, for example fixed `epsilon in (0,1]`, fixed small
`delta<=epsilon/(100T)`, and `T` polynomially larger than `d`. The privacy term
exceeds He's `d/(epsilon+delta)` when `T epsilon` is larger than a constant
multiple of `sqrt(d)`. It also exceeds the normalized nonprivate
`tilde O(sqrt(dT))` scale by a factor approximately `d^(1/4)/sqrt(epsilon)`
before the trivial `T` cap.

## 4. Source-interface match

The candidate uses bandit feedback, finite `K`, an exogenous deterministic
decision-set sequence, private context/reward records, and future-only JDP.
But its unit-norm completion and exact privacy ranges are not stated by the
official source. The official literal minimax is infinite. Hence FL fails
source typing before its lower lemma is considered.

## 5. Known theorem endpoints

- He Prop. 4.3 converts a stochastic-context estimation lower bound into
  `Omega(d/(epsilon+delta))`; the construction is i.i.d. and does not yield a
  growing privacy term.
- Chen Thm. 6.2 gives a `T`-independent privacy term for i.i.d. contexts, so an
  FL hard sequence cannot be covered by that stochastic model.
- Sarmasarkar Thm. J.8 has an adversarial-context upper with a
  `sqrt(T/epsilon)`-type correction, making the target exponent plausible but
  not proving necessity; its output and bounded GLM interface also differ.
- Shariff--Sheffet's fixed-set private MAB lower and private upper show that
  constant action sets cannot support the proposed adversarial-only claim.

## 6. Proposed controlling quantity

The proposed quantity is a **future-transcript contraction deficit** over a
finite nonstationary sign code:

`D(U,v,Alg)=sum_t |<u_t,theta_v>| Pr(sign(a_t)!=sign(<u_t,theta_v>))`.

It is observable to the analyst of a finite hard instance but not given to the
learner. It is not defined from final regret circularly: for the two-action
embedding, regret equals exactly `2D` by a separate algebraic identity.

## 7. ML consequence

The theorem would show that private contexts plus worst-case arrival create a
genuine horizon-growing price even though stochastic contexts permit an
additive horizon-independent price. This would make the context quantifier a
sharp statistical boundary.

## 8. Surprise

Future-only JDP permits the current action to depend freely on the current
private context. A growing lower bound must therefore arise only from how past
private contexts and rewards support future decisions, not from privatizing
the current recommendation. Establishing such a separation would be
structurally surprising.

## 9. Tightness target

The target matches the `sqrt(T/epsilon)` privacy exponent in the closest
adversarial upper endpoint, up to dimension and logarithmic factors, while
strictly improving the known additive `d/(epsilon+delta)` lower term in the
specified regime. It deliberately states one joint lower bound, not a sum of
two bounds from different families.

## 10. Required assumptions

Only `C_norm`, small approximate-DP delta, and a deterministic nonstationary
finite code family are used. There is no margin, diversity, covariance floor,
known distribution, or adaptive context. The norm and privacy-range choices
are still unauthorized source completions.

## 11. Observability

The learner sees the current two vectors and the selected noisy reward. It
does not see the code matrix in advance, the hidden sign vector, future rows,
or counterfactual reward. The theorem's adversary chooses the complete code
before interaction.

## 12. Computational claim

The lower bound applies to all learners, including unbounded-computation
learners. There is no oracle or runtime assumption. This is statistical, not
computational, hardness.

## 13. Finite mathematical object

Let `m=2 floor(d/4)` and split the first `m` coordinates into two equal blocks.
Let `U_ns` be the finite set of matrices
`U in {0,+1,-1}^{T x m}/sqrt(m/2)` such that every row has exactly one full
block of nonzero entries: rows `1,...,floor(T/2)` are supported on the first
block and the remaining rows are supported on the second block;
within each half, every signed row from the corresponding Rademacher cube
appears as evenly as integer rounding permits. Set

`A_t(U)={-u_t,+u_t}`

and `theta_v=gamma v/sqrt(m)` for `v in {+1,-1}^m`, with `gamma` chosen so
`||theta_v||<=1`. Rewards are
`r_t=<theta_v,a_t>+eta_t` with independent standard Gaussian `eta_t`.

This is a finite, deterministic-before-interaction, non-i.i.d. family. Its
two-block distribution switch prevents it from being a realization of the
single fixed context distribution quantified in Chen's theorem. Integer
rounding and unused coordinates are explicit and do not require a special
dimension.

## 14. Proposed central lemma

**`L_L` (unproved nonstationary future-JDP contraction).** For a universal
choice of `gamma=gamma(d,T,epsilon)` and every future-only
`(epsilon,delta)`-JDP causal action rule on the finite family in Field 13,
there exists `(U,v)` such that

`D(U,v,Alg) >= (c/2) min{T,d^(3/4)sqrt(T/epsilon)}`.

The negation is finite at every fixed parameter tuple: one action kernel for
each finite history satisfying all neighboring inequalities and with
`D` below the threshold for every `(U,v)` is a certificate against `L_L`.
No search non-hit would count as such a certificate.

## 15. Published upstream lemmas

He Thm. 3.2 and Prop. 4.3 are the closest estimation-to-regret lineage, but
their context difference is i.i.d. normal/truncated normal. Standard DP group
privacy, fingerprinting, or change-of-measure inequalities do not by
themselves produce `L_L` under the future-only interactive transcript. No
mandatory source supplies an exact upstream theorem.

## 16. Published downstream reductions

For `A_t={-u_t,+u_t}`, choosing the wrong sign loses exactly
`2|<u_t,theta_v>|`. Therefore `E[R_T]=2D(U,v,Alg)` by finite summation. Padding
unused coordinates and duplicating dominated actions embed the result into
larger `d` and `K`. These are complete algebraic edges and require no
estimation-to-bandit theorem.

## 17. Every unproved logical edge

1. the contraction inequality `L_L` itself;
2. verification that a growing deficit can coexist with the predictable
   two-block schedule rather than being defeated by parallel private phases;
3. handling approximate DP at the displayed `delta` scale;
4. showing the finite family does not collapse to the fixed-action/private-MAB
   near-free regime.

Items 2--4 are internal obligations of `L_L`; if they need independent
theorems rather than one transcript inequality proof, the lemma becomes a
bundle and FL fails the single-bridge gate.

## 18. Proof-obligation DAG

`finite code -> L_L transcript deficit -> exact two-action identity -> FL`,

plus the separate source-completion edge. Exact labels appear in
`BRIDGE_DAG_AUDIT.md`.

## 19. Number of independent new bridges

Conditioned on `C_norm`, the deliberately direct transcript lemma plus the
complete two-action identity is **one proposed new bridge**. He Prop. 4.3 is
not reused and receives no `PUBLISHED-EXACT` label. The bridge count would rise
to two if proving `L_L` first required a new estimation lower bound and then a
nonstationary embedding. At the actual fatal-gate order, the unauthorized
source completion already prevents admission.

## 20. Easiest falsifier

Construct a future-only JDP learner that treats the two deterministic blocks
as disjoint batches, uses parallel composition within a doubling schedule,
and obtains only an additive `O(d/epsilon)` privacy loss on every member of
`U_ns`. A rigorous upper bound below `L_L`'s threshold for this finite family
would kill the central lemma. Constant or one-dimensional action sets are
warning examples but are not by themselves members of the hard family.

## 21. Boundary cases

`K=1` and `T=1` have no growing privacy price. `d=1` collapses to a fixed
two-arm structure, so the target begins at `d>=4`. As `epsilon->infinity` the
specified regime ends; as `epsilon->0` the trivial `T` cap controls. Pure DP
`delta=0` is included. Repeated/constant sets favor near-free privacy and are
not the hard family. Orthogonal contexts can make nonprivate information,
rather than privacy, dominate. Contexts depending on public action history
are outside the literal source definition. Zero noise is a possible subclass;
the chosen Gaussian noise is exactly 1-sub-Gaussian. The code is intentionally
non-i.i.d.; an iid hard family would risk contradiction with Chen Thm. 6.2.

## 22. Direct-collision risk

Sarmasarkar supplies a matching-style adversarial upper exponent but no lower
necessity theorem. He supplies the lower methodology only for stochastic
contexts. No mandatory full text directly proves `L_L`; non-collision is not
novelty evidence. The larger risk is falsity via a phase-private upper bound,
not direct theorem collision.

## 23. Theorem-drift risk

The main risks are switching to adaptive contexts, invoking He's i.i.d.
reduction as though it typed the deterministic code, summing a nonprivate
lower bound from another family, or claiming an “additional” cost in a regime
where the displayed lower term is below nonprivate regret.

## 24. ICLR paper story

If `L_L` were true under a genuinely source-exact normalization, the paper
would identify a stochastic-versus-adversarial phase boundary for the price of
joint privacy and match the observed horizon exponent. The current official
source and frozen protocol do not type that statement, so this story cannot be
selected in the present phase.

## 25. Strongest Reviewer-2 rejection

“The official minimax class was never normalized, and the proposed hard code
may be defeated by privacy parallel composition across its deterministic
blocks. He et al.'s stochastic reduction does not establish the claimed
nonstationary transcript contraction.”

## Disposition

`KILL JDP-B1-FL AT FATAL GATE 1 — SOURCE MODEL CANNOT TYPE THE TARGET`.

The one-bridge conditional design is preserved only as a zero-credit diagnostic;
it is not a surviving formulation and does not authorize a kernel.
