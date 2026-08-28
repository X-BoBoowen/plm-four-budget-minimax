# SRD-2 — Frozen Lexicographic Strategy Comparison

The order below is the order frozen in `AUDIT_PROTOCOL.md`.  No scores are
averaged and survivor count is not a criterion.

## 1. Final ICLR false-positive control

- **P0:** strongest pre-probe filtering.
- **P1:** tied at the final gate because G7/G8/G9 and the complete paper bar
  remain conjunctive after signal.
- **P2:** tied only with its explicit rule that a lemma signal carries zero
  paper/novelty credit and cannot bypass post-signal audit.

No candidate is eliminated here.  P2 would be eliminated if the zero-credit
and no-bypass rules were removed.

## 2. Early stop of direct collision, hidden oracle and quantifier defects

All three retain these hard gates.  The R5, R6-K1, G01-C and theorem-covered
Round-7 controls still close.  Tie.

## 3. False-negative control for unknown proof structure

- **P0 fails:** it requires proof-architecture completeness and a full
  positive/negative paper stack before evidence.
- **P1 passes:** literal S3 permits one bounded uncertainty test.
- **P2 passes more robustly:** it explicitly distinguishes a local signal from
  full-theorem representativeness and prevents terminability from being defined
  as a complete theorem dichotomy.

P0 is lexicographically dominated and cannot be selected.

## 4. Single-probe decision value

- **P1:** high when the uncertainty already fits a conventional kernel; less
  clear for a central implication whose negation is not a full theorem branch.
- **P2:** higher because the probe asks whether one frozen mechanism survives,
  and either a certified lemma or counterexample changes the next allocation.

P2 leads, conditional on its anti-toy controls.

## 5. Cap and terminability

- **P1:** R4 demonstrates honest no-credit termination, but later practice
  overcorrected toward theorem-complete forks.
- **P2:** one probe, one route, one falsifier, no replacement, and mandatory
  close/park on cap exhaustion.  It accepts that the full theorem may remain
  open while the allocated sprint still terminates.

P2 does not define terminability as proof of a positive/negative main-theorem
dichotomy.  It defines termination operationally.

## 6. Resistance to outcome-dependent theorem drift

P0 is naturally strong.  P1 is strong when its candidate files are interpreted
literally.  P2 needs and supplies stronger controls: immutable claim, dependency
position, inputs, signal interpretation, disallowed claims and amendment
shutdown before observation.  With those controls, P2 is not dominated.

## 7. Auditability

P2 is best because each of three probe types has explicit permissions and
claim limits.  P1's ambiguity is the mechanism by which R5–R7 drift occurred.

## 8. Historical backtest

- P0 repeats Round-3 starvation and R7 proof-structure closures.
- P1 matches successful R4 and avoids G07 late-kernel ordering.
- P2 preserves every weak/strong control while flagging only G01-L and the
  smaller G02 implication as possible process false negatives, with no revival.

## Lexicographic verdict

`P2 — Lemma-sprint amendment to S3` is selected as the strategy recommendation.
It does not win by quantity or average score.  It preserves criteria 1–2,
strictly improves criterion 3 over P0, makes the P1 intent harder to
misimplement at criteria 4–7, and passes the historical controls at criterion
8.
