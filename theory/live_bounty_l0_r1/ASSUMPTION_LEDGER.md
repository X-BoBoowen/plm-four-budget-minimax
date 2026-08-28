# Assumption ledger

| ID | Assumption / interface | Status | Consequence |
|---|---|---|---|
| A1 | finite product-threshold domain and public block index | frozen / valid | one add/remove record maps to one block input |
| A2 | realizable i.i.d. PAC input | frozen / valid | conditional block samples are i.i.d. |
| A3 | improper hypotheses allowed | frozen / valid | Yan's improper output is not disqualifying |
| A4 | target privacy is substitution \((\varepsilon,\delta)\) | frozen / valid | may be obtained only after valid add/remove proof |
| A5 | one base mechanism on every finite length | required / missing | repair terminates B |
| A6 | base add/remove privacy across lengths | required / missing for outer learner | parallel composition cannot start |
| A7 | same-map accuracy for every \(m\ge m_0\) | required / missing | random block counts cannot invoke source theorem uniformly |
| A8 | deterministic public-dummy padding preserves i.i.d. accuracy | not assumed / false as a source inference | padding route fails |
| A9 | public block counts | forbidden / not used | no privacy model drift |
| A10 | fixed per-block sample size | forbidden / not used | no input-model drift |
| A11 | pure DP fallback | forbidden / not used | no stronger-model substitution |
| A12 | runtime from sample complexity | forbidden inference / not made | no computational claim |

No hidden assumption closes A5–A7.  In particular, privacy of an internal
`PrivateMedian` call is not privacy of the outer random-partition learner.

