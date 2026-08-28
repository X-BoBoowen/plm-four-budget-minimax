# ALS-HADAMARD-K1-R1 independent validation protocol

**Phase:** `ALS-HADAMARD-K1-R1 — AUTHORITY-COMPLIANCE AND INDEPENDENT LINEARIZATION AUDIT`  
**Freeze time:** `2026-08-10T19:53:36.0986661+08:00`  
**Status:** `FROZEN BEFORE NEW TESTS / SOURCE / EXACT CERTIFICATE / RECLASSIFICATION RESULT`  
**PI authorization attachment SHA-256:** `05664154ED8B397BD4E8CE7FBA0A73698D574A9B1FF053BBC24B511CB1740718`

## 1. Governing decision and hierarchy

The controlling PI decision is

> `REJECT ALS-HADAMARD-K1 TERMINAL 7 AS NOT EARNED UNDER THE CONTROLLING PI BAR — NO K2 AUTHORIZED`.

Authority order is original PI instruction, then the AI-authored K1 protocol,
then downstream result files. A protocol frozen before results cannot weaken
an upstream acceptance gate. K1-R1 is a correction audit, not a new kernel.

## 2. Frozen correction questions

1. Did K1 protocol C4/C5 split the original nonlinear positive-stability bar
   into a weaker spectral terminal 7 and a stronger basin terminal 8 without
   PI authorization?
2. Which A1--A5, fixed-point, manifold, and base-point linearization claims
   survive independent audit?
3. Does an independent Hessian/normal-equation calculation certify, at
   `b=4,L=4`, `J^2=J`, rank `256`, nullity `1280`, range equal to the explicit
   manifold tangent, and no Jordan chain?
4. Which claims must be withdrawn under the controlling PI vocabulary and
   terminal bar?

No invariant tube, nonlinear basin, probability, persistence, alternative
construction, or theorem target may be added.

## 3. Original-file immutability

The following pre-correction hashes are immutable and will be rechecked after
all correction work:

| Original artifact | SHA-256 |
|---|---|
| K1 protocol | `9BA738ECBC9730521F22120F4857DFA6BCC81A1096A6DEADC5692CE766F0C073` |
| K1 final decision | `6AEFA0EB7EA78292350A16B8ACDD42C1DF6FA2264191ABF3A2BF82A18B038483` |
| construction | `32E614FB55FA5C955F3AC9EED8610A21D2D8508DF97F8794F5A767E1EFF6840D` |
| fixed manifold | `45E3D67E0D8EA214C02877131FF8429CD1AF536EFC77B7E60A312118B9B2B61C` |
| Jacobian derivation | `C14214A3A5977AE4BEEB79960F9D778892CA593DC79D91F64E3D16D1B27EB140` |
| normal stability | `13D28DBF33F165299C2CBE269220FC8A8842663DE7AB46713D088B70DC283DD3` |
| proof audit | `0B096A1FDB22510721967EE2B29CD818D612B84A350BD25AA423D66DE56CA98E` |

No original K1 theory, strategy, validation, review, or literature file may be
overwritten. Historical terminal 7 remains visible but will be superseded in
new correction records.

## 4. Independent analytic route

Let `A_P,A_Q,A_R` be the three blocks of the differential of the CP map at the
frozen factors. Because the missing-half residual is orthogonal to every
second derivative term, independently form the objective Hessian

`H=[A_P A_Q A_R]^T[A_P A_Q A_R]`.

The ordered exact-minimization linearization must be derived only from the
three differentiated block normal equations:

`H_PP p^+ + H_PQ q + H_PR r = 0`,

`H_QP p^+ + H_QQ q^+ + H_QR r = 0`,

`H_RP p^+ + H_RQ q^+ + H_RR r^+ = 0`.

General Gauss--Seidel is not assumed idempotent. Idempotence may be concluded
only if the special Walsh block support and full pair-basis structure make the
first updated supported-mode block cancel the complete within-block tensor
cell while all support-changing cells are single-mode and overwritten.

## 5. Independent exact implementation

The correction implementation must not import, call, copy, or adapt
`validation.als_hadamard_k1.src.hadamard_k1` or its Jacobian routines. It will:

1. build the `b=4,L=4,ell=2,r=16,k=32` Walsh factors directly with
   `fractions.Fraction`;
2. construct the three differential blocks from raw CP monomials;
3. scale all differential entries by eight to exact integers and verify the
   Hessian diagonal blocks are `64 I`, `16 I`, `16 I`;
4. implement the sequential Gauss--Seidel action from the displayed Hessian
   equations, with exact rational division only;
5. verify `J^2-J=0` on all `1536` standard basis vectors;
6. build `256` explicit tangent vectors by freely varying the in-block
   `Q,R` coordinates and using the unique compensating `P` change;
7. build `1280` independent normal-complement vectors from all `P`
   coordinates and all off-block/missing-row `Q,R` coordinates;
8. verify exactly that all tangent vectors are fixed and all normal vectors
   are killed;
9. infer range, kernel, rank, nullity, and minimal polynomial from the exact
   direct-sum basis, not from floating eigenvalues.

No finite difference, floating eigensolver, automatic differentiation, old
implementation output, finite search non-hit, or theorem-level extrapolation
is admissible evidence.

## 6. Test-first order and falsifiers

Before source exists, tests must import the planned independent module and be
observed failing for that missing module. The tests then require:

- dimensions and exact Hessian diagonal-block residuals;
- all-standard-basis idempotence residual zero;
- tangent count `256`, exact fixed residual zero, and linear independence by
  unique in-block `Q/R` pivots;
- normal count `1280`, exact killed residual zero, and independence by the
  complementary raw-coordinate pivots;
- direct-sum dimension `1536`, rank `256`, nullity `1280`;
- minimal polynomial exactly `x(x-1)` and no Jordan chain;
- explicit cross-block, missing-support, and update-order attack vectors.

A certificate failure reduces or withdraws the corresponding claim. It never
authorizes a repaired construction.

## 7. Evidence and stop rules

Evidence order is exact analytic derivation, exact rational/integer
certificate, and only then nonbinding computational commentary. A program
failure or timeout is not a mathematical counterexample. The bounded run stops
after the single frozen `b=4,L=4` certificate and the analytic all-`b` audit;
there is no grid or second construction.

## 8. Claim and terminology bar

Even if every base-point linear claim passes:

- `normally attracting` is withdrawn under the controlling PI bar;
- `attracting fixed manifold` is withdrawn;
- `provisional structural signal` is withdrawn;
- the surviving language is `fixed manifold with independently certified
  base-point linear spectrum`;
- nonlinear stability, basin, probability, and random-model implications are
  `not proved`.

The mandatory corrected terminal is terminal 4 unless the fixed construction
itself fails:

`EXACT NONSINGULAR FIXED POINT ONLY; STABILITY UNRESOLVED — PARK WITHOUT CREDIT`.

## 9. Prohibitions

No new invariant-tube proof, normal-hyperbolicity invocation, escape search,
probability lower bound, `I+E` persistence proof, random experiment, Walsh
modification, K1B/K2, literature search, Idea, Program, abstract, or paper is
authorized. The bibliography must remain byte-identical.

## 10. Freeze observation state and amendment rule

Observed before freeze: the new PI rejection; all original K1 evidence and
terminal records; the seven matched authority hashes; the existing validation
inventory; the pre-correction bibliography, decision-log, and project-state
hashes. Not observed: any K1-R1 test result, independent source, exact
linearization certificate, correction Reviewer-2 disposition, or final
reclassification.

This protocol is immutable after its SHA-256 is recorded. Any correction must
be append-only, timestamped, disclose already observed evidence, and cannot
weaken the controlling PI bar.
