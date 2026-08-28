# PLM-4B-Q1-GLOBAL-UPPER-K3-R1 Correction Protocol

Status: `FROZEN BEFORE REPAIR PROOF, FALSIFIER, REVIEW, OR TERMINAL`

Freeze time: `2026-08-23T17:40:02.4486576+08:00`

## PI authority and reclassification

PI rejects original K3 Terminal A because K3 used additive public radii instead of the authoritative R3/O-K2/R-K1 max radii. Original K3 is historical and read-only. O-K2 and R-K1 remain certified; the controlling global-upper certificate count is zero at this freeze; formal progress remains `85%`.

## One correction route

1. Freeze the exact max-radius global estimator.
2. Prove the four max-radius cells form an exact public partition.
3. Verify literal equality between the correction safe predicates and the predicates certified by O-K2/R-K1.
4. Import each branch theorem only after that equality is established.
5. Prove the max-radius zero fallback directly from `max(r,h_n)>delta`.
6. Re-audit the radius-independent selector and `V/W/X` algebra, including zeros and tied minima.
7. Construct the Borel estimator separately for each fixed public `Gamma`, bound its worst-law risk, compare with the inner minimax infimum, and only then take the outer supremum.

## One falsifier

The sole adversarial falsifier attacks: additive/max eligibility drift; gaps or overlaps in the corrected partition; max-unsafe sequences with `q+X -> 0`; exact O/R safe-interface equality; ties and safe equalities; zero budgets; small `n`; `W/X`; and Q1 minimax order. Exact finite checks are diagnostic only.

## Immutable rules

- The seven strategy files are immutable after their hashes enter `DECISION_LOG.md`.
- No additive radius or constant-order substitute may enter the corrected selector.
- O/R definitions, constants, tolerances, floors, fallback, clipping, tie rule, loss, rate, and M1 quantifiers are unchanged.
- No branch theorem may be invoked outside its byte-matching certified safe predicate.
- No new procedure, data-dependent branch comparison, post-data denominator test, assumption, oracle, or rate is permitted.
- Lower bounds, variance embedding, Candidate-C1, novelty, experiments, and manuscripts are outside scope.

## Observation state at freeze

Observed: the PI correction, all specified authority hashes, original K3, O-K2, R-K1, R3 max-radius definitions, and the radius-independent K3 algebra. The definition-drift certificate was created as the required pre-proof correction record. Not observed: any K3-R1 partition proof, fallback proof, interface verdict, global theorem, falsifier result, review, or terminal.

## Amendment rule

Any correction must be append-only and state time, reason, and which K3-R1 proof/falsifier/review outcomes were already observed. No amendment may modify the estimator or relax a fatal gate.

