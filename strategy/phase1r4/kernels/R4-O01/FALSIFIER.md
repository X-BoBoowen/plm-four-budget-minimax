# R4-O01 Falsifier-First Stability Attack

## B1. Exact quantizer envelope

### Representable set and adjacent-cell proof

For `M>=0`, the positive normalized binary numbers are

`F_M^+={(1+j 2^-M)2^e: e in Z, j=0,...,2^M-1}`.

The real endpoint `2^(e+1)` is the first point of the next binade, so an upper
rounding carry is included without exponent clipping.  Let `a<b` be consecutive
positive representable numbers.  Round-to-nearest maps their interval at the
midpoint `(a+b)/2`; ties-to-even selects one endpoint at equality.  For either
branch,

`|Q_M(x)-x|/x <= (b-a)/(a+b)`.

Inside a binade, write `a=k 2^(e-M)`, `b=(k+1)2^(e-M)` with
`k>=2^M`.  The ratio is `1/(2k+1)` and is largest at `k=2^M`.
Across the upper boundary it is `1/(2^(M+2)-1)`, which is smaller.  Therefore
the exact global relative envelope is

`q_M := 1/(2^(M+1)+1)`,

and, for every `x>0`,

`(1-q_M)x <= Q_M(x) <= (1+q_M)x`.

Equality in the absolute error is allowed at a midpoint and is unaffected by
which ties-to-even endpoint is selected.  In particular `q_0=1/3`; the `M=0`
case is not treated by an asymptotic machine-epsilon shortcut.  `Q_M(0)=0`.
The absence of underflow and overflow is essential: it makes this envelope
global over every exponent.  Negative values obey the same envelope after the
preserved sign, although the second moment is nonnegative.

## B2. Persistent-state propagation

### Same-gradient-history comparison

Fix one coordinate and one arbitrary gradient history with `a_t=g_t^2`.  Let

```text
r_t     = beta_2 r_{t-1} + (1-beta_2) a_t,
z_t     = beta_2 vbar_{t-1} + (1-beta_2) a_t,
vbar_t  = Q_M(z_t) = (1+delta_t)z_t,
```

where `|delta_t|<=q_M` and both states start at zero.  With
`e_t=vbar_t-r_t`, the exact recurrence is

`e_t=beta_2(1+delta_t)e_{t-1}+delta_t r_t`.            (B.1)

Thus rounding is reinjected at every step; it is not a one-time perturbation.
If `|g_t|<=G` and

`rho_M:=beta_2(1+q_M)<1`,

then `0<=r_t<=G^2` and iteration of (B.1) gives the uniform same-path bound

`|e_t| <= q_M G^2/(1-rho_M)`.                           (B.2)

The condition is automatic for all sufficiently large `M`, but can fail for
small `M` when `beta_2` is close to one.  Failure of this envelope condition is
not divergence evidence: actual nearest rounding may produce a sticky cell
rather than the worst-case sign sequence used in (B.2).

### Bias correction and denominator

Let `b_t=1-beta_2^(t+1)>=1-beta_2` and
`h_t(v)=1/(sqrt(v/b_t)+epsilon)`.  For all `v,w>=0`,

```text
|h_t(v)-h_t(w)|
 <= |sqrt(v/b_t)-sqrt(w/b_t)|/epsilon^2
 <= sqrt(|v-w|/b_t)/epsilon^2.                         (B.3)
```

Combining (B.2)--(B.3),

`|h_t(vbar_t)-h_t(r_t)|`
` <= G sqrt(q_M)/[epsilon^2 sqrt((1-beta_2)(1-rho_M))]`. (B.4)

If the same gradient history also satisfies `|g_t|<=G`, bias correction gives
`|mhat_t|<=G`.  The difference between the two adaptive directions on that
same history is therefore `O(sqrt(q_M))`, and the one-step parameter-update
difference is `eta_t O(sqrt(q_M))`.

These implications stop at a same-history update bound.  They do not compare
the rounded and full-precision trajectories, whose future gradients differ.

### Why positive epsilon does not finish the falsifier

Positive `epsilon` globally bounds each inverse denominator by `1/epsilon`,
and when both second moments vanish it suppresses their absolute difference.
It does not make `v -> 1/(sqrt(v)+epsilon)` globally Lipschitz in `v`; (B.3) is
only one-half Hölder at zero.  Nor does it prevent a small persistent change in
the cyclic preconditioner from breaking an exact cancellation between nonzero
component gradients.

## B3. From updates to trajectories and stationarity

### Generic bounded-trajectory estimate is too weak

On a compact region where all component gradients are bounded and the relevant
bias-corrected second moments are bounded below away from zero, the cycle map
is locally Lipschitz.  Combining the least-squares gradient Lipschitz bound,
moment recursions and (B.2) yields a comparison of the schematic form

`Delta_{t+1} <= (1+K eta_t)Delta_t + K eta_t q_M`,

where `Delta_t` collects trajectory and state differences.  Since
`sum_{t<T} eta_t=Theta(log T)`, discrete Gronwall gives at best

`Delta_T <= K' q_M T^p`                                      (B.5)

for an instance-dependent `p>0`.  The same conclusion with `sqrt(q_M)` in
place of `q_M` follows without a lower second-moment bound.  A factor
`T^p 2^-M` cannot vanish for an arbitrary sublogarithmic schedule and therefore
does not falsify the frozen claim.

### Certified partial stability lemma

The following standard robust-drift implication can be proved directly by the
Lyapunov recursion and is the strongest valid falsifier output obtained here.

**Lemma (partial; robust cycle drift).**  Fix a frozen least-squares instance
and suppose, for all sufficiently large `M`:

1. full-precision and rounded trajectories enter one common compact set;
2. after the finite bias-correction transient, their `m`-step slow-time drifts
   `H_0` and `H_M` satisfy
   `sup_w ||H_M(w)-H_0(w)|| <= K sqrt(q_M)`;
3. `H_0` has a root `w_*` with `grad F(w_*)=0` and is uniformly strongly
   monotone there:
   `<H_0(w),w-w_*> >= mu||w-w_*||^2`; and
4. cycle-discretization remainders are `O(eta_t^2)`.

Then the recursion for `V_t=||w_t-w_*||^2`, using
`2ab<=mu a^2+b^2/mu`, gives

`limsup_t ||w_t^M-w_*|| <= K_1 sqrt(q_M)`

(with a possibly weaker constant/exponent if only the global Hölder bound is
available), hence

`limsup_t ||grad F(w_t^M)|| <= K_2 sqrt(q_M)`.            (B.6)

The prefix RMS statistic has the same asymptotic upper envelope because every
finite transient contributes `o(1)` to `S_T^2`.

For a sequence `M_k->infinity`, choose a time `T_k` after which the fixed-`M_k`
prefix statistic is at most `2K_2 sqrt(q_{M_k})`, and enlarge it so that
`T_k>=2^(M_k^2)`.  Defining the run precision `M(T)=M_k` on
`[T_k,T_{k+1})` produces

`M(T)/log_2 T <= 1/M_k ->0`

and `S_T^{M(T)}->0`.  Thus the positive claim is impossible for every instance
satisfying assumptions 1--4.

This is a genuine schedule-level conclusion, not a single stable-instance
example.  It remains **partial** because the frozen premise that one
full-precision trajectory has polynomial stationarity does not imply compact
robustness or strong monotonicity of the Adam cycle drift.

### Regime audit

| Regime | What the analysis establishes | Why it does or does not decide |
|---|---|---|
| Full-rank quadratic | `F` is strongly convex, but the normalized cyclic Adam drift need not inherit strong monotonicity merely from `grad F` | full rank alone is insufficient for the lemma's assumption 3 |
| Rank-deficient quadratic | `F` is strongly convex only on its data range; coordinatewise preconditioning can move in null directions | gradient stationarity ignores null drift, but compactness/robust drift still need proof |
| Component gradients vanish at aggregate optimum | second moment and numerator vanish together; positive `epsilon` makes the local method gradient-like | natural stable subclass, but not every frozen instance interpolates |
| Nonzero component gradients at aggregate optimum | the limiting moment states are periodic and nonzero; exact cancellation can be altered by quantization | this is the unresolved dangerous regime |
| `lambda=0` | no decay drift; interpolation stability is clearest | allowed but not representative of all instances |
| `lambda>0` | adds harmonic shrinkage; full-precision stationarity constrains but does not remove cyclic cancellation | no all-class implication derived |
| Bias correction | bounded transient; tends exponentially to one | transient is harmless only after boundedness is known |
| Fixed `M` | partial lemma gives an `M`-dependent residual tending to zero as `M->infinity` | fixed precision alone cannot decide universal schedules |
| Diverging sublog `M(T)` | diagonal schedule works under the partial lemma | unavailable without robust asymptotic control for every candidate instance |

### Structural obstruction to a global falsifier

The frozen premise controls only the single full-precision trajectory from the
chosen initialization.  It does not state that the trajectory is an attractor,
that the slow-time drift is monotone, or that the initialization is separated
from a basin boundary.  A vanishing, consistently signed state-rounding
perturbation could in principle move a trajectory lying on a separatrix into a
remote basin.  If the escape time is polynomial in `1/q_M`, then every
sublogarithmic schedule still leaves enough horizon to escape.  The partial
lemma cannot rule out exactly this construction mechanism.

## B4. Falsifier verdict

`PARTIAL STABILITY RESULT — DOES NOT DECIDE`

The exact envelope and robust-drift lemma eliminate stable/interpolating
mechanisms and show how a sublogarithmic diagonal schedule would defeat them.
They do not prove that every fixed instance with the required full-precision
rate has that robustness.  Consequently the existential claim remains
unresolved and the frozen primary construction route must be executed.
