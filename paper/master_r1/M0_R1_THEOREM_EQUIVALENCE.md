# M0 / Master-R1 Mathematical Equivalence

## Exact extraction audit

All `.tex` files were traversed in deterministic relative-path order.

| Object | M0 count | R1 count | M0 SHA-256 | R1 SHA-256 | Result |
|---|---:|---:|---|---|---|
| theorem/lemma/proposition/corollary/definition environments | 14 | 14 | `58BD18A3649C7D9686744EEE9330A182E67E8B6D00BCB39CAFBB56A83782F875` | same | byte-identical |
| proof environments | 9 | 9 | `557E822FBFA523466696D79F17FF5123AF142A8F75F49941E6716A52D0291DB8` | same | byte-identical |
| equation/align/gather environments | 97 | 97 | `6C1BEBD2F69EB5061814CF71B4EF74BF3185559F6C708268A7B6D2F7B05D1035` | same | byte-identical |

## File audit

Every appendix source is byte-identical to M0.  The complete theorem source
`sections/03_main_characterization.tex` is byte-identical.  Changes within
`sections/04_capacity_mechanisms.tex` and `sections/05_matching_upper.tex`
are confined to contextual/attribution sentences outside every theorem and
proof environment.  Displayed model, rate, estimator, and lower-family
formulas are byte-identical.

## Verdict

No theorem statement, quantifier, assumption, proof step, formula, rate,
estimator, hard family, or scientific scope drift was detected.  Terminal E
is not triggered.
