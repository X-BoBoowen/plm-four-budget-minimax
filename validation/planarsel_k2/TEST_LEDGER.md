# PLANARSEL-K2 test and computation ledger

Status: `AUDIT SUPPORT — CONTINUOUS THEOREMS REST ON SYMBOLIC PROOFS`.

## 1. Test-first sequence

1. Certificate-schema tests were written before
   `planarsel_k2_certificates.py`; the first run failed with
   `ModuleNotFoundError`.
2. Rare-face, malformed-CD, half-population and exact dual-witness routines
   were implemented minimally; the suite passed 8 tests.
3. The exact n4 basis-extractor test was added before its function and failed
   at import.  The extractor was then implemented and the suite passed 9
   tests.
4. The complete n4 formula mesh test was added before
   `n4_core_certificate`; it failed at import.  After implementation, the
   first run exposed a test-fixture counting error (`331`, not `334`, ordered
   denominator-96 core points).  The domain count was independently
   enumerated and the expectation corrected; no mathematical tolerance or
   certificate condition was relaxed.
5. Extended mass/geometry frame tests were then added and passed before the
   full driver was run.

## 2. Fresh suite

The final suite contains 11 tests covering:

- complete count enumeration for every `n=4,...,20`;
- rare-face moment entries, off-diagonal cancellation and scalar margin;
- rare threshold, dominant overlap and out-of-domain rejection;
- K1 half-population regression;
- malformed weight rejection;
- exhaustive exact dual-witness schema;
- pointwise equality-basis extraction;
- all 331 denominator-96 ordered n4 core masses under the closed formula;
- deterministic extended mass and PSD-geometry frames.

Fresh result before state freeze:

```text
Ran 11 tests
OK
```

## 3. Exact outputs

`output/exact_certificates.json` contains four rare-face and four n4 core
records with rational weights, moment matrices, slack matrices and residuals.
It is a replay record; universal validity comes from the symbolic interval and
sign proofs.

`output/extended_falsifier.json` records:

- all 17 budgets `n=4,...,20`;
- 33--69 rational masses per budget;
- 133 exact rational PSD geometries;
- 129,143 mass/geometry pairs;
- 14,866,607 exactly evaluated count losses;
- every budget's worst normalized witness, active counts and residual;
- zero strict promoted counterexamples.

For every budget, the worst finite witness in this frame is an exact equality
at the smallest-mass boundary.  This does not prove the universal conjecture.

## 4. Evidence levels

- rare-face theorem: `EXACT SYMBOLIC`, with rational regression;
- n4 core atlas: `EXACT SYMBOLIC`, with rational mesh regression;
- literal n5 template failure: `EXACT SYMBOLIC/RATIONAL`;
- alternative n5/n6 pointwise bases: `EXACT RATIONAL ISOLATED`;
- extended falsifier: `EXACT RATIONAL FINITE SEARCH`, not continuous proof;
- no interval-only or floating result enters the controlling terminal.

## 5. Interpretation guardrails

An exact finite search remains finite.  Zero counterexamples, equality on a
mesh, solver success and pointwise basis extraction cannot establish
continuous core coverage.  Conversely, the exact negative coefficient in the
literal n5 template refutes only that template; it is not a counterexample to
(CD).

