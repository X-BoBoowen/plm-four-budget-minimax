# R5-R1-SOURCE-RECOVERY-A0 parent and R1-PF audit

## 1. Admission rule

Only S1 and S3 enter this audit because their resolution statuses are,
respectively, `PARTIALLY RESOLVED — EXACT RESIDUAL SPECIFIED` and
source-supported `STILL OPEN ON THE AUDITED INTERFACE`.  S2 is closed at
generation: `DIRECT CURRENT RESOLUTION — SOURCE QUESTION CLOSED`.

This file audits source-exact parents only.  It creates no formulation,
candidate theorem, proof plan, probe design or novelty claim.

## 2. Provisional parent `A0-P-S1`

1. **Source-exact residual question.** For positive, predetermined GD
   stepsizes, unknown stopping time, last iterate, all smooth convex objectives:
   determine the optimal function-value anytime exponent
   `p_star in [q,4/3]`, where
   `q=2 log_2(1+sqrt(2))/(1+log_2(1+sqrt(2)))≈1.119`.
2. **Exact theorem delta.** Zhang et al. supply the lower endpoint as an
   achievable rate; Tsai et al. v1 supply the upper endpoint as an impossibility
   threshold.  The delta is a nonmatching minimax exponent, not a constant.
3. **Native ML consequence.** It determines the precise price of an unknown
   stopping horizon for vanilla GD and whether multiscale long-step schedules
   can approach the `4/3` obstruction.
4. **Representative finite/parametric obligation.** A bounded, certifiable
   finite-prefix schedule/adversary envelope must distinguish a genuine
   multiscale exponent law from a transient finite-horizon improvement.  This
   is only an obligation class; no enumerator or probe is designed here.
5. **One principal route.** Derive a sharp multiscale potential connecting the
   count, placement and magnitude of large positive steps to last-iterate error,
   simultaneously subsuming the silver-style construction and the
   quadratic/Huber obstruction.
6. **Independent falsifier.** A certified adversarial smooth-convex family at
   a growing sequence of horizons that forces every proposed multiscale
   schedule law back to one current endpoint.  A numerical non-hit is not a
   certificate.
7. **Positive outcome.** A matching exponent, or a substantial exponent
   improvement accompanied by a structural large-step theorem that explains
   the residual gap.
8. **Certified negative outcome.** A source-interface lower-bound family that
   tightens the obstruction to the known constructive rate, thereby closing
   the minimax exponent negatively for stronger schedules.
9. **Remaining dependency graph.** Central multiscale large-step bridge ->
   standard smooth-convex interpolation/performance estimates -> asymptotic
   conversion -> last-iterate rate.  The audit sees one nonstandard bridge;
   concentration, representation and computation breakthroughs are absent.
10. **Strongest standard-reduction objection.** This may collapse to a
    performance-estimation-program refinement or to the existing silver
    schedule/Huber adversary with different bookkeeping.  Survival therefore
    requires a structural multiscale theorem, not a finite-horizon optimizer
    or a small exponent nudge.
11. **Collision confidence.** Moderate only.  The direct upper and lower
    frontier papers are known; no novelty credit is awarded, and a future
    formulation must undergo a fresh theorem-level collision audit.
12. **ICLR paper-floor pre-mortem.** Reject if the best output is a constant,
    a tiny exponent improvement, a horizon-specific schedule, a best-iterate
    result, or a numerical PEP observation.  A matching boundary plus the
    structural long-step law, or a comparably strong two-sided consequence,
    can clear the floor without large experiments.

### Gate disposition

| Kill condition | Result |
|---|---|
| Same-interface theorem already resolves it | Not triggered by audited sources |
| Constant/nonessential exponent only | Not triggered at parent level; exact minimax exponent remains, but this becomes fatal if a future result only nudges it |
| Changes access/algorithm class | Not required |
| Hidden oracle | Not required |
| No representative finite/symbolic obligation | Not triggered; a bounded certificate class exists, though it is not yet designed |
| Two breakthroughs after central bridge | Not identified |
| Both sides below ICLR floor | Not triggered conditionally; structural matching boundary is potentially paper-level |
| Large GPU/proprietary environment | Not required |

Disposition:

> `SOURCE-EXACT PARENT SURVIVES RESOLUTION AUDIT — NOT AN IDEA, NOT A THEOREM, NOT PROBE-AUTHORIZED`

## 3. Provisional parent `A0-P-S3`

1. **Source-exact residual question.** Under the 2024 episodic transition-RKHS
   Assumption 1 alone, obtain no regret and then the order-optimal dependence on
   `T,H` and kernel complexity.
2. **Exact theorem delta.** Existing audited upper bounds require restricted
   eigendecay/local geometry, average-reward optimistic closure, or a joint GP
   prior with smooth value functions; available lower matching is largely a
   kernel-bandit reduction.
3. **Native ML consequence.** It would delimit when nonlinear transition
   structure alone is sufficient for exploration and long-horizon control.
4. **Representative finite/parametric obligation.** None presently separates
   the full adaptive-value confidence issue from the minimax RL lower-bound
   issue without first choosing a new formulation.  This fails the bounded
   obligation gate.
5. **One principal route.** A uniform confidence theorem over history-adaptive
   value functions is the obvious positive route, but it does not also supply a
   sharp horizon-sensitive lower bound.
6. **Independent falsifier.** A transition-RKHS MDP family with unbounded
   adaptive target complexity could refute no-regret under Assumption 1, but no
   bounded certificate is yet specified.
7. **Positive outcome.** Same-interface no-regret with a source-native
   complexity term.
8. **Certified negative outcome.** A source-interface impossibility family
   showing Assumption 1 alone permits linear regret.
9. **Remaining dependency graph.** Adaptive Bellman confidence/identifiability
   -> efficient optimistic or posterior planning -> genuinely RL-specific
   lower bound with matching `H` and kernel dependence.  At least two, likely
   three, nonstandard obligations remain.
10. **Strongest standard-reduction objection.** The positive branch may be a
    restricted-kernel theorem already represented by the 2023 paper, while the
    negative branch may reduce to a contextual/kernel bandit and fail to explain
    horizon dependence.
11. **Collision confidence.** Low-to-moderate because the permitted forward
    coverage is deliberately narrow.  No search non-hit or novelty credit is
    used.
12. **ICLR paper-floor pre-mortem.** A no-regret theorem under another closure
    assumption, or a bandit-only lower bound, would not close the source object.
    The exact target is paper-level but not a one-bridge bounded program at this
    intake stage.

### Fatal-gate disposition

- **Killed below parent floor:** no representative finite/symbolic obligation
  on the unformulated full interface, and the central adaptive-confidence step
  still leaves independent efficient-planning and RL-specific matching-lower-
  bound obligations.
- This is not a declaration that S3 is scientifically unimportant or solved.
  It is an allocation judgment under the frozen one-bridge parent bar.

Disposition: `CLOSED AT R1-PF — SOURCE OPEN, PROGRAM TOO BROAD / MULTI-BREAKTHROUGH`.

## 4. Frozen lexicographic selector

After fatal gates, only `A0-P-S1` remains.  Therefore no numerical ranking or
subjective tie-break is needed.  For completeness, it dominates the null at
the frozen criteria because its residual is source-exact, same-interface
resolution risk is bounded by explicit current upper/lower theorems, one
central bridge is visible, both directions can change the unknown-horizon GD
judgment, and a CPU/symbolic certificate class is conceivable.  S3 is removed
before selection and S2 never enters.

## 5. Hostile Reviewer-2 audit

### Against S1

- **“This is just closing an exponent gap.”** Sustained unless the future work
  proves a structural multiscale law; a small numerical improvement is below
  the paper floor.
- **“Tsai v1 may already contain the only interesting obstruction.”** Live:
  a future formulation must be non-corollary and must survive peer-review or
  correction risk in the v1 source.
- **“Finite performance estimation will not prove an anytime exponent.”**
  Sustained.  The representative bounded obligation can only certify or kill a
  mechanism; it cannot be reported as the main theorem.
- **“Signed steps could evade the lower bound.”** Irrelevant to this parent:
  the source interface is positive steps.  Moving to signed steps would kill
  source exactness.
- **“Upper and lower routes are two breakthroughs.”** The parent survives only
  under the explicit hypothesis that a common multiscale large-step law is the
  bridge; a formulation audit must kill it if this unification fails.

### Against S3

- **“The open problem bundles identifiability, algorithm design and a sharp
  lower bound.”** Sustained and fatal under this round's one-bridge rule.
- **“The 2025 GP result makes the question look smaller.”** Rejected as a
  direct collision because its Bayesian prior and smoothness quantifiers are
  different; nevertheless it raises the contribution bar.
- **“A bandit reduction is not an RL theory paper.”** Sustained for the lower
  branch and contributes to closure below floor.

## 6. Parent set

Surviving source-exact parents: `{A0-P-S1}`.  Count: `1`.

This survivor has zero Idea, Program, novelty and paper credit.  It is not a
selected formulation and cannot trigger a probe or proof.
