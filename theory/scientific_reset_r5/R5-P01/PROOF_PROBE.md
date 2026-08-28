# R5-P01 Frozen Proof Probe

**Freeze time:** `2026-08-11T19:28:03.6178418+08:00`  
**Observed result:** `NO`

## B1 obligation

Reduce each phase fraction, prove that its least period is
`q_j/gcd(|a_j|,q_j)`, and prove the least common period is their LCM. The
enumerator must independently check equality at `Q` and inequality for every
positive `r<Q` for the finite test tuples.

## B2 obligation

Write the two attention outputs explicitly on the payload-swap pair. Equal PE
and equal key-content must imply equal logits and equal weights. Swapping the
two payloads must preserve their weighted sum while swapping the correct
label. Then compare the target exponential against `L-1` distractors to obtain
the stated denominator bound.

## Required outputs

For every finite case: tuple, reduced component periods, predicted `Q`, checked
phase residuals, minimality status, swap-output residual, paired error, and
softmax-bound residual. Float trigonometry is forbidden; phases are represented
as rational residues modulo one.

