# ANYTIME-GD-FORM-A0 final decision

## Authority and frozen artifacts

The controlling PI decision is:

> `ACCEPT R5-R1-SOURCE-RECOVERY-A0 TERMINAL 1 — AUTHORIZE SOURCE-EXACT FORMULATION AUDIT OF THE SOLE S1 PARENT; NO PROBE AUTHORIZED`

The FORM-A0 protocol was frozen at
`2026-08-13T19:51:22.0919661+08:00` with SHA-256
`DA6E0A4E062C9FAED83320F0BA9D58BC51474B586EA785CE4F80324C4AA0AD1B`.
No amendment was made.

The simultaneous formulation batch was frozen at
`2026-08-13T20:00:23.5155232+08:00`.  Its canonical prefix is the first
`17,284` bytes of `theory/anytime_gd_form_a0/FORMULATION_AUDIT.md`, ending at
`<!-- FROZEN-SIMULTANEOUS-BATCH-END -->`, with SHA-256
`42DF8CFB2B613FD3CFF80722EB5EBEE2CA3C08A85F1EB0E59E0DB4ED96EB8B19`.
It contained two cards (`AGD-F1`, `AGD-F2`) and an empty F3 tombstone.  No card
was added or changed after observation.

The current Tsai--Fatkhullin--Zhang--He source remained
`arXiv:2607.02053v1`, with no publication, withdrawal, later version or theorem
correction found as of `2026-08-13`.  The current PDF is byte-equal to the
recovered source and has SHA-256
`213A192F311FD2F834D105D9373A699BA7AAE400B910AFC6228C2C2BB84183A2`.

## Exact source boundary

The audit used one positive predetermined infinite schedule, smooth convex
objectives with an attained minimum, last-iterate function value, and an
every-horizon guarantee under the source normalization

\[
R_n(\eta)=\sup
\frac{f(x_{n+1})-f(x^*)}{\tfrac12\|x_1-x^*\|^2}.
\]

The only source-supported exponent interval is

\[
q=\frac{2\log_2(1+\sqrt2)}{1+\log_2(1+\sqrt2)}
\le p_\star\le\frac43.
\]

The upper endpoint need not be attained; `not o(n^{-p})` gives a limsup or
subsequence obstruction, not an all-large-horizon lower bound; and the
adversarial objective may vary with the horizon.  No formulation altered
these quantifiers.

## Card dispositions

### `AGD-F1`

`KILL AGD-F1 AT FORMULATION AUDIT`.

At its exact join horizons `n=3^j`, the frozen ternary schedule has

\[
R_{3^j}(\eta^{F1})\ge
\frac{(3^{4/3}-3)^2}{4}>0
\]

by direct substitution into Tsai et al. Lemma 3.1.  This is a complete
source-legal algebraic countercertificate to the proposed schedule, not a
search result.

### `AGD-F2`

`KILL AGD-F2 AT FORMULATION AUDIT`.

The theorem-level outer quantifiers are coherent, but the first proposed
lemma does not define its scale cell, state map, transition relation, defect
or feasible certificate domain.  Making it valid requires both an arbitrary-
schedule finite-state representation theorem and an independent sharp
defect/value theorem.  The card therefore fails the one-bridge and
representative finite-obligation gates and cannot authorize a probe.

### F3

`NO F3 FORMULATION GENERATED`.

The frozen batch correctly left this slot empty: the available construction
would require both a finite-to-infinite representation theorem and a separate
minimax value evaluation.  No backfill was permitted.

## Collision and paper-floor result

Eight supplemental primary full texts were read, reaching the frozen cap.
They cover silver recursive gluing, long-step certificates, finite-length
composition/concatenation, BnB-PEP, and the 2026 stepsize-hedging update.  No
same-interface F1/F2/F3 theorem was found.  In particular, schedules available
for every prescribed finite length have quantifiers `for every n, exists
h^(n)`, not the required `exists one eta^infinity, for every n`.  This absence
does not confer novelty and cannot cure either fatal formulation defect.

F1 and F2 would each meet the paper floor if true and genuinely single-bridge;
F1 is false for its frozen schedule and F2 is not a bounded one-bridge proof
program.  F3 is absent.  No card reaches the selector.

## Scientific-credit and action boundary

- Formal progress remains `30%`.
- DIMTRANS remains correct and parked.
- `R5-R1-EXEC` remains permanently closed.
- S2 remains directly resolved by the current same-interface theorem.
- S3 remains below the one-bridge allocation floor.
- S1 is closed without replacement.
- Active Idea, Program, candidate theorem, probe, proof, experiment, abstract
  and paper counts remain zero.
- No novelty, proof, allocation, Idea, Program or paper credit is created.
- No probe design or execution is authorized, and there is no automatic pivot.

## Single terminal

`NO FORMULATION CLEARS — CLOSE S1 PARENT WITHOUT REPLACEMENT`

The exact next PI decision, if any, is whether to accept and close
`ANYTIME-GD-FORM-A0` at this terminal.  That acceptance would not authorize a
new source search, formulation, probe, proof, experiment, Idea, Program or
paper.
