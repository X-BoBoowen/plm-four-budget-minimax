# JDP-B1-FORMULATION-A0 Boundary and Falsifier Audit

Status: `COMPLETE — NO PROOF OR SEARCH-NON-HIT USED AS EVIDENCE`

## 1. Shared source-level boundary

Before testing either candidate display, the literal source class has
unbounded scale. The `T=1,d=1,K=2` family
`A_1={-M,+M}`, `theta in {-1,+1}`, zero noise gives minimax regret at least
`M`; taking `M` arbitrarily large is an exact finite witness for every fixed
`M` and proves divergence of the unnormalized inf--sup. Future-only JDP is
vacuous at `T=1`.

This is the easiest decisive falsifier of “source-exact finite rate”. The
remaining tests diagnose the conditional `C_norm` cards only.

## 2. Mandatory fifteen-case matrix

| Boundary | FU diagnostic | FL diagnostic | Verdict |
|---|---|---|---|
| `K=1` | Regret is identically zero; the displayed positive terms are only upper slack. | No positive lower is possible; FL explicitly starts at `K>=2`. | Consistent only with FL exclusion. |
| `d=1` | A scalar private-width theorem would still be required; no dimension obstacle. | The proposed nonstationary block code does not exist and fixed two-arm structure is a near-free warning. | FL starts at `d>=4`; no universal one-dimensional claim. |
| `T=1` | Future-only JDP has empty protected output; any privacy penalty is artificial, although an upper bound may contain slack. | A growing privacy lower is false. | FL requires `T>=C d^(3/2)/epsilon`. |
| `epsilon -> infinity` | Privacy term tends to zero and target reduces to nonprivate regret. | Outside the stated `epsilon<=1` lower regime; no extrapolation. | No conflict. |
| `epsilon -> 0` | The additive display exceeds the trivial regret cap; a complete theorem needs `min{2T, RHS}`. | `min{T,...}` prevents exceeding the horizon. | FU becomes vacuous; FL remains bounded. |
| `delta=0` | Requires a pure-DP mechanism; none of the closest approximate-DP weighted mechanisms supplies it. | Included in the proposed information lemma. | FU gains an additional bridge risk. |
| `delta>0` | Gaussian/tree mechanisms exist but their exact utility is `T`-growing or i.i.d.-specific. | Restricted to `delta<=epsilon/(100T)` so approximate-DP failure cannot dominate the lower. | Nonempty but unproved. |
| Constant action sets | Reduces to fixed linear bandits, where phased/parallel privacy can be near-free; FU should recover that. | Cannot support an adversarial-only growing lower. | Any FL proof covering this subclass is false. |
| Repeated contexts | Private batching may amortize releases; favorable for FU. | A direct falsifier route for `L_L` if its two blocks can be decomposed into repeated subproblems. | Serious FL risk. |
| Orthogonal contexts | Creates maximum design turnover; tests whether FU hides a determinant/effective-dimension power of `T`. | Too little repetition may make ordinary information, not privacy, the bottleneck. | Neither search non-hit nor intuition certifies a theorem. |
| Contexts fixed before interaction | This is the formal source-typed adversary and the quantifier used by both conditional cards. | The finite code is fixed before learner randomness. | Typed under the formal dataset map. |
| Contexts depend on public action history | The official neighboring-fixed-sequence definition does not type such strategies. | Same. | Out of source; cannot be used to rescue either fork. |
| Zero noise | Legal under conditional 1-sub-Gaussianity; context privacy remains. | Could only strengthen the learner relative to the Gaussian hard family. | No automatic lower transfer from noisy to noiseless. |
| High noise | Noise proxy may be at most 1 after normalization; arbitrary larger noise changes the model. | The hard family uses exact standard Gaussian noise. | Source gives the proxy but no reward bound. |
| Stochastic-context subclass | Chen Thm. 6.2 is the closest positive result, subject to its bounded model and `a_{-t}` output. | Any iid hard family yielding the displayed growing term risks direct contradiction with Chen. | FL code is deliberately deterministic nonstationary. |
| Privacy term dominated by nonprivate regret | FU still gives a lower-order privacy price, which is the intended story. | Such a regime would not establish an additional cost; FL restricts to `T epsilon >> sqrt(d)` and dimension/privacy values where its term exceeds the normalized benchmark. | FL interpretation is regime-dependent. |

The table has sixteen rows because `delta=0` and `delta>0`, explicitly split in
the prompt, are audited separately.

## 3. FU lower-bound compatibility

In the conventional normalized small-privacy regime,
`d/epsilon` is not smaller than He's `d/(epsilon+delta)` except for constants
and logarithms when `delta` is controlled. FU therefore has no obvious rate
contradiction with the displayed known lower endpoint. The compatibility is
conditional on adding the same normalization and a legal reward-sensitivity
model; those conditions are precisely what the official source omits.

At `K=1` or `T=1`, the positive additive term is harmless upper slack, not an
asserted price. At extreme privacy, the trivial horizon cap is required.

## 4. FL versus Chen

Chen Thm. 6.2 quantifies over contexts sampled i.i.d. from one fixed
distribution. The proposed `U_ns` uses a deterministic distribution switch:
the first and second halves occupy disjoint coordinate blocks. That fixed
sequence is not generated under Chen's theorem's quantifier. Thus the target
is designed not to *formally* contradict Chen.

This does not support truth. If the lower proof uses an iid mixture, averages
over a random permutation that restores exchangeability, or selects a hard
member that is actually constant/iid, the fork must be killed by the Chen
boundary. No such proof is supplied in this phase.

## 5. Finite falsifiers

### FU

1. **Source-scale certificate:** the finite `{-M,+M}` one-round family above.
2. **Sensitivity certificate:** two legal sub-Gaussian realized reward records
   with arbitrarily large separation show that an undeclared global-sensitivity
   calibration is undefined.
3. **Width certificate:** for a fixed candidate mechanism, a finite orthogonal-
   then-collinear sequence whose certified total width exceeds the claimed
   threshold.
4. **Privacy certificate:** a neighboring finite record pair and future-action
   event violating the likelihood inequality.

### FL

1. A formally future-JDP learner with a proved `O(sqrt(dT) polylog +
   d polylog/epsilon)` upper bound on **every** member of `U_ns`.
2. A finite action kernel satisfying all neighboring inequalities and keeping
   `D(U,v,Alg)` below the `L_L` threshold for all finite `(U,v)`.
3. A proof that `U_ns` decomposes into independent repeated blocks for which
   parallel composition gives only additive privacy cost.
4. Any use of an iid hard member that contradicts Chen's stochastic positive
   theorem.

Failure to find one of these certificates would not establish the candidate
lemma.

## 6. Boundary verdict

The exact source-scale certificate already kills both source-exact finite
formulations. Conditional FU has no rate contradiction but fails dependency
and sensitivity tests. Conditional FL is nonvacuous and avoids an immediate
Chen contradiction by construction, yet repeated-block private phasing is a
credible finite falsifier route. No certified FL counterexample or proof is
claimed.
