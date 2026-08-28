# Independent first-pass instructions

Work without consulting any internal audit, dependency ledger, historical review, or expected proof route. For every packet:

1. Restate the claim in your own notation and enumerate every quantifier.
2. Re-derive each implication from the displayed assumptions. If derivation fails, identify the first unsupported line.
3. Check conditioning sigma-fields, measurability, model membership, public information, and all endpoint cases.
4. Try to construct an admissible counterexample before accepting the step.
5. Run exact checks only as supporting evidence. A successful script is not a proof; a failed or unavailable script is not a counterexample by itself.
6. Mark one of `PASS`, `FAIL`, or `NEEDS CLARIFICATION`, give exact page/equation locators, and record confidence and materiality.

Use `FAIL` only for a stated implication that is false or unsupported under its quantifiers. Use `NEEDS CLARIFICATION` where notation, scope, or a hidden convention prevents a determinate verdict. Do not infer correctness from the absence of a found counterexample.
