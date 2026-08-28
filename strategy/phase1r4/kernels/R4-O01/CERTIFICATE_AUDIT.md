# R4-O01 Proof and Certificate Audit

## Audit rule

Every item is evaluated against the frozen positive claim and the valid
all-class falsifier definition.  A clean local lemma cannot compensate for a
missing construction or global quantifier.

## Eighteen-item audit

| # | Attack | Audit result | Consequence |
|---:|---|---|---|
| 1 | Line-by-line logical implication | Quantizer envelope follows from adjacent floats; state bound follows from (B.1) only under `beta_2(1+q_M)<1`; denominator bound is global Hölder; robust-drift conclusion uses four explicit extra assumptions | local chain passes with conditions; it is not an all-class implication |
| 2 | Every assumption and use | Gradient boundedness enters (B.2); positive `epsilon` enters (B.3); compactness, drift closeness, strong monotonicity and summable cycle remainder enter the partial lemma; finite alphabet and fixed optimizer tuple enter C2 | no hidden assumption in the stated partial result; the missing global bridge is explicit |
| 3 | `T=1` and large `T` | `T=1` updates and bias corrections are defined; all rate/escape claims concern sufficiently large `T`; no finite-`T` observation was promoted | pass as a scope audit, but no construction rate exists |
| 4 | `M=0`, fixed `M`, diverging sublog `M(T)` | exact envelope includes `q_0=1/3`; the same-path contraction may fail at small `M`; fixed-`M` stability alone is rejected; the partial lemma constructs a genuine diverging sublog diagonal schedule | cases distinguished; positive uniform obligation remains unmet |
| 5 | fixed `epsilon->0+` | all selected `epsilon` values remain strictly positive; falsifier constants can blow as `epsilon^-2`; Gupta's `epsilon->0` divergence is not imported | no excluded zero-epsilon mechanism; no uniform-in-epsilon claim |
| 6 | `beta_1=0` | legal boundary and frozen grammar choice; no first-moment rounding is added | pass |
| 7 | `beta_2` near zero/one | B2 states the exact `beta_2(1+q_M)<1` condition and does not treat its failure as instability; the construction fixes `beta_2=1/2` | no all-range stability claim; global falsifier fails here |
| 8 | `lambda=0` | explicitly legal and used by the grammar; `lambda>0` is discussed but not covered by the partial theorem | faithful construction; negative result remains partial |
| 9 | Rank-deficient data | one-/two-sample reductions and null-direction issue are recorded; no claim that full rank alone makes Adam drift monotone | pass as an audit; no global elimination |
| 10 | Zero aggregate gradient/nonzero components | pair and triangular exact families distinguish raw cancellation from cyclic normalized cancellation | pass; this is the central unresolved construction cell |
| 11 | Rounding ties | adjacent-cell envelope includes exact midpoints and ties-to-even; no candidate itinerary exists to audit tie identities | envelope passes; signal obligation not reached |
| 12 | Exponent transition | upper binade carry is treated as the same real endpoint; no clipping/underflow/overflow is used | pass |
| 13 | Identical full/rounded instance | every analysis keeps data, order, initialization and parameters fixed; only `vbar` storage changes | pass |
| 14 | Constants depending secretly on `M,T` | `q_M` is explicit; partial-lemma constants are independent of `T,M` after a large-`M` threshold, while convergence thresholds `T_k` may depend on fixed `M_k` in the diagonal construction | partial result passes; construction supplies no `c,C,alpha,T_0` |
| 15 | `limsup` versus finite subsequence | quantifier audit uses the full schedule and the partial falsifier yields `S_T->0`, stronger than a subsequence; construction has no lower bound | no quantifier switch; signal fails |
| 16 | Parameter divergence versus stationarity | same-path and trajectory errors are explicitly not equated with `S_T`; pair/triangular checks use aggregate gradient; no parameter-distance lower is claimed | pass |
| 17 | Tang/Gupta absorption | ten fields show Tang is an all-component sufficient upper with horizon-dependent parameters; Gupta is a both-moment 8-bit one-step lower | no exact collision, but no result beyond their neighborhood was certified |
| 18 | Most likely error if the result is wrong | the partial lemma could be overapplied by assuming single-trajectory FP convergence implies robust monotone cycle drift; the construction could confuse algebraic `H_0(0)=0` with an invariant actual trajectory or ignore a benign mantissa residue | both risks are prevented by withholding signal |

## Certificate disposition

### Passing certificates

- exact quantizer relative envelope for every `M>=0`;
- conditional same-gradient-history persistent-state and denominator bounds;
- a correctly quantified partial robust-drift falsifier with a genuine
  sublogarithmic diagonal schedule;
- exact low-dimensional/cancellation identities for the analyzed families;
- exact-object noncollision field map.

### Decisive failures for signal

- no all-class implication from the full-precision premise to robust drift;
- no fixed construction satisfying the full-precision saddle/invariant
  obligations;
- no exact rounding itinerary or all-residue transverse forcing;
- no full-precision polynomial `S_T` certificate on a candidate;
- no rounded iteration-level lower bound, remote basin or common constants;
- no uniform proof over every sublogarithmic precision schedule.

## Audit verdict

The partial results are internally usable under their stated assumptions, but
the signal certificate fails multiple conjunctive obligations.  No exact
collision or global falsifier supports closure.  The only audit-compatible
terminal state is `KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT`.
