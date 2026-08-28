# Global Upper Theorem Status

## Frozen target

The candidate was

\[
\sup_{P\in\mathcal P(F_\mu,F_\pi)}E|\widehat\beta-\beta(P)|
\le C L_\star
\]

for every `n`, budget tuple, and Appendix class pair, followed by the exact
minimax outer supremum.

## Positive components established in R1

1. The Appendix critical-radius condition embeds into TAME HCS at radius
   `s vee sqrt(log n/n)` (and its treatment analogue).
2. With a conventional measurable ERM interface, localized basic
   inequalities give the required first-stage rates with a displayed
   confidence parameter.
3. Edge eligibility prevents a linear `a h_n` or `b h_n` leakage.
4. At the level of the stated Theorem 3.1, O and R reduce to
   `q+T_mu` and `q+T_pi` and their tails integrate.
5. The total-error O/R comparison is a universal factor-two lemma.

## Fatal component

The four-candidate frozen selector chooses D on the exact rational singleton
family in `BRANCH_SELECTION_LEMMA.md`. The D numerator and denominator are
identically zero, the frozen denominator truncation returns zero, the true
coefficient is one, and `L_star ->0`.

Therefore the candidate theorem for the frozen estimator is false.

## Source limitations that remain after the fatal result

- The public v1 package states but does not prove generic Theorem 3.1 and does
  not expose the promised explicit-`lambda` formula.
- Neither source supplies measurable approximate selectors for arbitrary
  Appendix classes.
- Appendix Theorem A.1 states the global A/D upper but does not spell out a
  denominator-safe budget branch. Its statement may still be correct via a
  different constant-factor selector.

## Formal status

`GLOBAL UPPER THEOREM NOT PROVED IN R1`.

The K2 lower law remains valid. The formal Idea remains approved at 55%, but
Program approval remains withheld. R1 does not assert that no global upper
proof exists; it closes only the frozen reduction.

