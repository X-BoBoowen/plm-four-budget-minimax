# JDP-ADV-LB-K0 Kernel Protocol

Status: `FROZEN BEFORE SCIENTIFIC OBSERVATION`

Phase: `JDP-ADV-LB-K0 — NORMALIZED FUTURE-JDP LOWER-BOUND FALSIFIER-FIRST KERNEL`

## 0. PI authority and lineage boundary

The phase records and executes exactly:

> `ACCEPT JDP-B1-FORMULATION-A0 EVIDENCE; REJECT ITS TERMINAL-C AS A GLOBAL SCIENTIFIC CLOSURE`

This creates one new normalized lineage. It does not reopen `B1-OP01`,
`JDP-B1-FU`, or `JDP-B1-FL`, and it does not repair the omitted source model.
All old source-exact IDs remain closed. Formal progress remains exactly `30%`;
no Idea, Program, theorem, proof, abstract, experiment, or paper is created.

The unique question is whether the exact normalized two-block family below
forces horizon-growing privacy regret, or whether a legal phase-private
learner defeats that same family. No other hard family or general lower-bound
program is in scope.

## 1. Canonical normalized model

For known finite horizon `T`, dimension `d in 4 N`, and `K=2`:

1. At round `t`, the learner sees only the current unordered decision set
   `A_t={-u_t,+u_t}`, where `||u_t||_2=1`; it does not see future sets.
2. The learner chooses `a_t in A_t` and observes `Y_t in {-1,+1}` with
   `P_theta(Y_t=1 | H_{t-1},A_t,a_t)=(1+<theta,a_t>)/2`.
3. `||theta||_2<=1` and every legal instance satisfies
   `|<theta,u_t>|<=1/2`.
4. The complete context sequence is fixed before interaction. The learner is
   causal, may be randomized and computationally unbounded, and knows
   `T,d,epsilon,delta`, the family specification, and the first/second-half
   boundary, but not the hidden member or future row order.
5. The private record is `x_t=(A_t,Y_t)`. Replacement adjacency changes only
   one such record. For every `t`, neighboring complete input sequences, and
   measurable `E subseteq A_{t+1} x ... x A_T`, future-only JDP requires
   `P(a_{t+1:T} in E)<=exp(epsilon)P'(a_{t+1:T} in E)+delta`.
   The current action and past actions are not in the protected output.
6. `epsilon in (0,1]` and `delta in [0,epsilon/(100T)]`.
7. Loss is expected pseudo-regret
   `E sum_t (max_{a in A_t}<theta,a>-<theta,a_t>)`, with expectation over
   learner and reward randomness.

This model is a PI-authorized normalized successor, not a transcription of the
old under-specified source.

## 2. Exact finite two-block hard family

Write `m=d/2` and `b=d/4`. The first block of active coordinates is
`I_1={1,...,b}` and the second is `I_2={b+1,...,2b}`; coordinates
`2b+1,...,d` are zero. Let `H_b={-1,+1}^b`.

The parameter regime is

`T in 2^(b+1) N`, `T epsilon >= d^(5/2)`,

and

`gamma=(1/8)d^(5/4)/sqrt(T epsilon)`.

For `v in {-1,+1}^m`, define

`theta_v=(gamma/sqrt(m))(v_1,...,v_m,0,...,0)`.

For `j in {1,2}` and `s in H_b`, let `u^(j,s)` be supported on `I_j` with
entries `s/sqrt(b)`. In half `j`, every oriented row `u^(j,s)` occurs exactly

`q=T/2^(b+1)`

times, in an arbitrary order. The family contains every within-half
permutation of these multisets and every `v`. The two halves are not
interleaved. Although `s` and `-s` induce the same unordered action set, the
oriented code is retained to make the migration literal; duplicate induced
instances do not alter the supremum. The family is finite and nonempty.

The construction gives `||theta_v||_2=gamma<=1/8` and
`|<theta_v,u^(j,s)>|<=gamma/sqrt(2)<1/2`. Binary rewards are therefore legal.
No Gaussian reward from the old diagnostic card survives this normalized
model.

No block, row, adaptive order, code, reward law, or hidden variable may be
added after freeze. If this finite migration is internally inconsistent, the
only legal outcome is Terminal D.

## 3. Candidate lower lemma

Label: `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

With the fixed universal constant `c_0=2^-12`, the candidate is:

> For every legal `(d,T,epsilon,delta)` above and every causal future-only
> `(epsilon,delta)`-JDP learner, there is a member `(U,v)` of the exact finite
> family such that
> `E[R_T]>=c_0 min{T,d^(3/4)sqrt(T/epsilon)}`.

The quantifier order is

`for all legal d,T,epsilon,delta -> for all legal learners -> exists (U,v)`.

In the frozen regime, the minimum equals the second branch. The lemma is
about total regret only; it asserts neither an additive privacy penalty nor a
privacy-only decomposition.

## 4. Same-family nonprivate baseline

The preregistered baseline obligation is a uniform causal nonprivate upper
bound on this exact family of the form

`B_np <= C sqrt(d T log(1+T/d)) + C d log(1+T)`

for a universal numerical `C`, derived from a fully stated linear-bandit or
online-regression theorem whose reward and access interface matches the
binary model. A valid separation regime must explicitly satisfy

`B_np=o(d^(3/4)sqrt(T/epsilon))`

along an infinite legal parameter sequence. Failure to give both the bound
and the regime places the scientific result below threshold.

## 5. Primary lower route (used only after the falsifier)

The sole positive route is `L_L`, a direct future-transcript contraction:

1. split neighboring histories and parameter pairs into explicit chains;
2. contract the law of future actions under future-only JDP;
3. convert transcript indistinguishability into sign-recovery error for the
   fixed Rademacher code;
4. propagate approximate-DP `delta` without hiding it in asymptotic notation;
5. apply the exact weighted sign-error identity for total pseudo-regret.

Every imported theorem must be quoted by exact theorem number and with its
full input/output interface. If this route requires both a new private
estimation lower theorem and a separate nonstationary bandit embedding, it is
double-bridge and cannot produce Terminal B.

## 6. Mandatory adversarial falsifier, first

Before any positive contraction claim, attack the exact family with one legal
phase-private learner using, where valid:

1. reset at the half-horizon block boundary;
2. actual parallel composition on disjoint records;
3. within-block exploration or information collection, one bounded private
   sufficient-statistic release, then exploitation;
4. the exact balanced-Rademacher Gram identity;
5. bounded binary-reward sensitivity;
6. fixed low-switching/doubling phases;
7. free dependence of the current action on the current context;
8. a uniform regret decomposition into exploration/delay, statistical error,
   DP perturbation, bad events, and the two blocks.

The privacy proof must trace a changed block-1 record through all block-2
actions, justify zero influence after a reset when claimed, include shared
randomness, and prove rather than name parallel composition. Output
perturbation must cover every bounded replacement neighbor.

A theorem `B_priv=o(d^(3/4)sqrt(T/epsilon))` on every member along one infinite
legal parameter sequence is an exact falsifier. It triggers Terminal A and
stops the positive route. A non-hit, failed derivation, simulation, or
unsupported phase intuition is no evidence for the lower lemma.

## 7. Exact/heuristic evidence labels

- `EXACT SYMBOLIC`: finite algebra or a complete theorem proof.
- `PUBLISHED-EXACT`: a primary theorem with exact matching interface.
- `CERTIFIED`: rigorous rational/interval or primal/dual bound with a checked
  certificate.
- `FLOATING-POINT HEURISTIC`: numerical evidence only.
- `SEARCH NON-HIT`: zero truth, novelty, or non-collision credit.
- `UNRESOLVED`: an implication not established or falsified.

The word “exact” may be used only after a finite reduction is proved. Solver
failure, timeout, or absence of a witness is never a mathematical certificate.

## 8. Optional finite LP boundary

An LP is optional and may use only `d=4`, tiny legal `T`,
`epsilon=log 2`, `delta=0`, and the binary-reward model. Before implementation
it requires known-feasible, known-infeasible, rational-versus-float, residual,
and privacy-neighbor tests. A floating solution is heuristic. Exact status
requires a rational primal or dual certificate checked independently. No tiny
LP may establish or refute asymptotic scaling.

## 9. Stopping rules

Stop immediately when any of the following is certified:

1. a legal private learner satisfies the little-o falsifier condition;
2. the normalized model or finite family violates its own norm, probability,
   privacy, nonemptiness, or quantifier requirements;
3. the lower route is forced to change the family, privacy definition, reward
   law, exponent, or add an adaptive/context block;
4. the only positive route is double-bridge;
5. the evidence remains insufficient after the fixed falsifier and direct
   transcript audits.

No new ID, family, code, block, or replacement program may be generated.

## 10. Legal terminals

Exactly one terminal must control:

- **A:** `EXACT FAMILY FALSIFIED — KILL JDP-ADV-LB-K0; NO INFERENCE ABOUT OTHER HARD FAMILIES`
- **B:** `LOWER KERNEL SIGNAL — SINGLE TRANSCRIPT-CONTRACTION BRIDGE SURVIVES FALSIFIER; REQUEST PI PROOF AUTHORITY`
- **C:** `KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT`
- **D:** `NORMALIZED MODEL OR FINITE FAMILY INCONSISTENT — CLOSE K0 WITHOUT CREDIT`

Terminal B additionally requires: a valid same-family nonprivate little-o
regime; no certified falsifier; one and only one surviving new bridge; all
other edges elementary or published-exact; and Reviewer-2 acceptance at the
kernel-signal level. No terminal authorizes proof expansion automatically.

## 11. Amendment and scope lock

After freeze, this file is immutable. A necessary clerical correction must be
an appended amendment in `DECISION_LOG.md` stating time, reason, exact changed
meaning, and whether any learner/lower/literature result had been observed.
Result-driven relaxation is forbidden. The family, exponent, normalization,
privacy definition, reward law, and terminal bar cannot be amended in K0.

## 12. Freeze receipt

- Definition time: `2026-08-13T21:50:31.1185822+08:00`.
- Observation state: only the PI prompt and pre-existing A0 authority files
  were read. No new literature, learner construction, lower derivation, LP,
  or numerical result was observed.
- SHA-256 convention: because a file cannot contain its own final digest, the
  canonical pre-receipt/body digest is recorded here after the body is fixed;
  the SHA-256 of this complete frozen file is recorded externally in
  `DECISION_LOG.md` before scientific work.
- Canonical pre-receipt/body SHA-256:
  `7A57FB7541F068A853FA8AC8F4CF9345B3740EBB1595285F8B9636DDC795C273`.
