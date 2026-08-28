# ANYTIME-GD-FORM-A0 targeted collision ledger

## Audit boundary

- Audit date: `2026-08-13` (`Asia/Shanghai`).
- Native interface: one fixed, positive, predetermined infinite stepsize
  schedule; smooth convex objectives with an attained minimum; function-value
  worst-case ratio; last iterate; one guarantee for every horizon.
- Core sources outside the supplemental cap: Kornowski--Shamir (2024),
  Zhang--Lee--Du--Chen (2025), and Tsai--Fatkhullin--Zhang--He
  (`arXiv:2607.02053v1`).
- Supplemental primary-full-text cap: eight. Exactly eight were read. A search
  non-hit is assigned no novelty weight.
- The hashes below identify the exact full-text bytes read. Journal metadata
  was checked against the publisher page where available; arXiv version and
  update metadata were checked against the current arXiv record.

## Current-core-source update

The current `arXiv:2607.02053` PDF downloaded on `2026-08-13` is still version
1, submitted `2026-07-02`; no later version, withdrawal, formal publication, or
theorem correction was present. Its SHA-256 is
`213A192F311FD2F834D105D9373A699BA7AAE400B910AFC6228C2C2BB84183A2`, byte-for-byte
equal to the recovered v1 source. The controlling exponent interval remains

\[
\frac{2\log_2(1+\sqrt2)}{1+\log_2(1+\sqrt2)}\le p_\star\le\frac43.
\]

## Supplemental primary full texts

### C1. Altschuler--Parrilo, stepsize hedging I

- Title/authors: *Acceleration by Stepsize Hedging I: Multi-Step Descent and
  the Silver Stepsize Schedule*, Jason M. Altschuler and Pablo A. Parrilo.
- Date/status/version: arXiv v1, `2023-09-14`; *Journal of the ACM* 72(2),
  Article 12, 2025, DOI `10.1145/3708502`.
- Stable URL: <https://arxiv.org/abs/2309.07879>.
- Full-text SHA-256: `8ADD6B082A0DD43473C97469362122BFDBCDB965A9C292BF37BE62C4ECBA9752`.
- Controlling loci: Theorem 1.1; Theorem 2.2; Lemmas 3.1--3.2; Theorem 4.1.
- Interface/horizon/direction: nonadaptive positive silver steps; the main
  theorem is strongly convex, distance based, and stated at power-of-two
  horizons. The paper discusses an infinite schedule but does not prove the
  source-native smooth-convex every-prefix exponent theorem.
- Collision result: strong ancestor of recursive gluing, but no direct F1
  endpoint/arbitrary-prefix theorem, no F2 all-schedule lower theorem, and no
  F3 finite-to-infinite duality.

### C2. Altschuler--Parrilo, stepsize hedging II

- Title/authors: *Acceleration by Stepsize Hedging II: Silver Stepsize
  Schedule for Smooth Convex Optimization*, Jason M. Altschuler and Pablo A.
  Parrilo.
- Date/status/version: arXiv v1, `2023-09-28`; *Mathematical Programming*,
  online 2024 / volume 213 (2025), DOI `10.1007/s10107-024-02164-2`.
- Stable URL: <https://arxiv.org/abs/2309.16530>.
- Full-text SHA-256: `FD25E2000FFC373D78991E09DC8CC77E6C163BA04F0DB184904448912A902529`.
- Controlling loci: Definition 2.1, Theorem 1.1, Lemma 2.3, Theorem 3.4.
- Interface/horizon/direction: Definition 2.1 specifies one explicit infinite
  positive schedule, but Theorem 1.1 certifies only horizons `n=2^k-1`, with
  function-value exponent `log_2(1+sqrt(2))`; Theorem 3.4 glues complete
  binary blocks.
- Collision result: closest gluing ancestor to F1, yet it neither controls all
  intervening prefixes nor reaches `4/3`. It supplies no F2/F3 result.

### C3. Grimmer, long steps

- Title/author: *Provably Faster Gradient Descent via Long Steps*, Benjamin
  Grimmer.
- Date/status/version: arXiv v5, updated `2024-02-05`; *SIAM Journal on
  Optimization* 34(3):2588--2608, 2024, DOI `10.1137/23M1588408`.
- Stable URL: <https://arxiv.org/abs/2307.06324>.
- Full-text SHA-256: `82F4822A2FF7AFB2C3DB2AED7ACC3096C231CCCD057C541F61180D4E809CF25E`.
- Controlling loci: Conjecture 1.1; Theorems 2.1, 3.1, 3.2--3.4.
- Interface/horizon/direction: certified finite `straightforward` patterns are
  cycled; the proved gains are derived from fixed finite blocks, and the
  stronger growing-rate claim is conjectural.
- Collision result: finite-block/PEP ancestor only. It does not give an
  exact-`4/3` every-prefix schedule, the sharp `q` impossibility, or a common
  dual characterization.

### C4. Grimmer--Shu--Wang, accelerated objective gap/gradient norm

- Title/authors: *Accelerated Objective Gap and Gradient Norm Convergence for
  Gradient Descent via Long Steps*, Benjamin Grimmer, Kevin Shu, Alex L. Wang.
- Date/status/version: arXiv v4, updated `2024-04-12`; *INFORMS Journal on
  Optimization* 7(2):156--169, 2025, DOI `10.1287/ijoo.2024.0057`.
- Stable URL: <https://arxiv.org/abs/2403.14045>.
- Full-text SHA-256: `65D9ED082DEA5D7EB031C55687E81C5D6523380AE2F5D1FCF6F44CEB570716A2`.
- Controlling loci: Theorems 1--3 and Propositions 1--2.
- Interface/horizon/direction: positive long-step schedules with
  `O(N^{-log_2(1+sqrt(2))})` terminal objective/gradient guarantees on their
  recursively selected finite horizons; not one source-native infinite
  every-prefix schedule.
- Collision result: an exponent/finite-certificate neighbor, not a direct
  central-bridge collision for F1, F2, or F3.

### C5. Grimmer--Shu--Wang, composition framework

- Title/authors: *Composing Optimized Stepsize Schedules for Gradient
  Descent*, Benjamin Grimmer, Kevin Shu, Alex L. Wang.
- Date/status/version: arXiv v2, updated `2025-09-15`; *Mathematics of
  Operations Research*, published online `2025-11-04`, DOI
  `10.1287/moor.2024.0764`.
- Stable URL: <https://arxiv.org/abs/2410.16249>.
- Full-text SHA-256: `C75A6EE85B829D59EC83B28EB347FB2D05D7AAD78887B50F8391CD1E49053F70`.
- Controlling loci: Definitions 1--7; Theorems 1--5; Conjectures 1--2.
- Interface/horizon/direction: composable finite schedules and constructions
  for every prescribed length. The schedule selected at length `n` is a
  member of a length-indexed family, not shown to be the length-`n` prefix of
  one fixed infinite schedule.
- Collision result: the closest current finite-horizon composition framework.
  It does not prove arbitrary-prefix F1, all-schedule F2, or an F3
  finite-to-infinite minimax law. A standard specialization of its composable
  classes would fall below this round's formulation bar.

### C6. Zhang--Jiang, concatenation framework

- Title/authors: *Accelerated Gradient Descent by Concatenation of Stepsize
  Schedules*, Zehao Zhang and Rujun Jiang.
- Date/status/version: arXiv v2, updated `2026-02-14`; *SIAM Journal on
  Optimization* 36(2):1182--1210, published `2026-06-24`, DOI
  `10.1137/25M173898X`.
- Stable URL: <https://arxiv.org/abs/2410.12395>.
- Full-text SHA-256: `DD9BC4E52C40BAADC11998677623A418FF2FFC26C86A2E69EA228668971527DD`.
- Controlling loci: Definitions 2.4, 2.5, 2.7; Theorems 2.6, 3.1, 3.2, 4.13,
  5.2, 5.7.
- Interface/horizon/direction: primitive/dominant finite schedules are
  concatenated into a family `h^(n)` available for every prescribed `n`, with
  last-iterate exponent `log_2(1+sqrt(2))`. The construction is not a nested
  prefix family and hence is not an anytime schedule in the source sense.
- Collision result: no direct F1/F2/F3 collision. Its every-length result is
  a particularly important false friend: `for every n, exists h^(n)` is not
  `exists eta^infinity, for every n`.

### C7. Das Gupta--Van Parys--Ryu, branch-and-bound PEP

- Title/authors: *Branch-and-Bound Performance Estimation Programming: A
  Unified Methodology for Constructing Optimal Optimization Methods*,
  Shuvomoy Das Gupta, Bart P. G. Van Parys, Ernest K. Ryu.
- Date/status/version: final author-hosted journal PDF; *Mathematical
  Programming* 204:567--639, 2024, DOI `10.1007/s10107-023-01973-1`.
- Stable URL: <https://ir.cwi.nl/pub/34900/34900.pdf>.
- Full-text SHA-256: `6E660372E6874D0A65BF7DE46798DDD9CE5DEF84B747770904B82DF2FF6D263A`.
- Controlling loci: Lemma 2 (smooth-convex interpolation), the finite-`N`
  outer BnB-PEP QCQP in Section 3, and Section 6 certificate examples.
- Interface/horizon/direction: exact/global method design for a prescribed
  finite horizon `N`; the optimization variables and certificate size grow
  with `N`.
- Collision result: relevant certification machinery but not a uniform
  finite-to-infinite theorem. Merely proposing a larger finite PEP would be a
  standard-method fatality, not F1/F2/F3 novelty.

### C8. Altschuler--Parrilo, 2026 expository update

- Title/authors: *Stepsize Hedging: an Alternative Mechanism for Accelerating
  Gradient Descent*, Jason M. Altschuler and Pablo A. Parrilo.
- Date/status/version: arXiv v2, updated `2026-06-02`; expository article,
  *ICS News*, May 2026.
- Stable URL: <https://arxiv.org/abs/2605.31386>.
- Full-text SHA-256: `90A526103F7BC4354632F55AD420006ECE3AA5A9E617CC9CE3EF9EB952058F53`.
- Controlling loci: Theorems 1--3 (expository restatements), Section 4, and
  Section 5 Outlook.
- Interface/horizon/direction: synthesizes silver/hedging results and cites
  Kornowski--Shamir and Zhang et al. as the anytime extensions. It states no
  later sharp exponent, no `4/3` every-horizon construction, and no matching
  `q` impossibility theorem.
- Collision result: current lineage confirmation, not a direct theorem
  collision.

## Theorem-lineage collision matrix

| Source | F1: exact `4/3` constructive every-prefix | F2: exact `q` all-schedule obstruction | F3: exact finite-to-infinite duality |
|---|---|---|---|
| C1 hedging I | Ancestor: recursive/power-of-two gluing; interface and conclusion differ | No | No |
| C2 hedging II | Closest ancestor: infinite silver definition, theorem only at `2^k-1` and exponent `log_2 rho` | No | No |
| C3 long steps | Finite cyclic certificate only | No | No |
| C4 objective/gradient long steps | Finite recursive horizons, same older exponent | No | No |
| C5 composition | Strong finite-horizon near neighbor; length-indexed schedules, not nested prefixes | No | No finite-to-infinite value theorem |
| C6 concatenation | Strong every-length false friend: quantifiers are reversed | No | No |
| C7 BnB-PEP | Methodological tool for bounded prefixes only | Methodological tool only | Finite-`N` optimization, no limit/duality theorem |
| C8 2026 outlook | Reports existing anytime lineage, no new endpoint theorem | Reports existing lineage, no new lower endpoint | No |

## Collision verdict

No supplemental source directly proves an F1, F2, or F3 target under the
source-native quantifier order. This is **not** a novelty finding. F1 is
nevertheless eliminated by a source-lemma consistency certificate, and F2 by
its frozen formulation's uninstantiated finite-state bridge; F3 was empty at
generation. Collision non-detection therefore does not rescue any card.
