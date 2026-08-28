# PLANARSEL-K1 Test Ledger

Status: `AUDIT SUPPORT — NOT A CONTINUOUS-DOMAIN PROOF`

## 1. Test-first record

The falsifier was implemented after the certificate schema and tests were written.
The recorded red-to-green sequence was:

1. The first test invocation failed because `planarsel_k1_search.py` did not yet
   exist.  This was the intended implementation gate.
2. After the minimal exact-certificate layer was added, tests for the heuristic
   primal solver and the half-population construction were added and initially
   failed.
3. The corresponding implementations were then added without relaxing any
   assertion or tolerance.
4. The final fresh suite contains 11 tests and passes in full.

No solver failure, timeout, or search non-hit is classified as mathematical
evidence.

## 2. Covered obligations

| Test | Evidence level | Obligation |
|---|---|---|
| count enumeration | exact integer | verifies all \(\binom{n+2}{2}\) count vectors are present |
| known K0 certificate | exact rational | regression check against the audited \(n=3\) witness |
| all-\(n\) corner family | exact rational | checks the inherited lower-family equality witness |
| malformed certificate rejection | exact logic | prevents partial weights or wrong normalization from passing |
| non-PSD geometry rejection | exact rational | checks \(G\succeq0\) independently |
| violated CD matrix | exact rational | confirms a deliberately invalid Loewner certificate fails |
| rational/float consistency | cross-level | prevents floating arithmetic from silently changing the residual sign |
| hand counterexample schema | exact rational | checks the complete finite dual-witness audit path |
| equality-basis extractor | exact rational | checks exact linear reconstruction for a selected basis |
| K0 extremal heuristic | floating heuristic | sanity-checks only the exploratory primal minimax routine |
| half-population certificate | exact rational | verifies the multivariate-hypergeometric construction beyond the K0 corner |

## 3. Fresh execution

Command environment: bundled CPython 3.12 runtime supplied by the shared
workspace.

Fresh result on 2026-08-12 (Asia/Shanghai):

```text
Ran 11 tests in 0.089s
OK
```

The falsifier driver then exited successfully and regenerated:

- `output/falsifier_summary.json`;
- `output/cd_checks.json`.

## 4. Certificate levels

### Exact rational

- enumeration of every \(q\in\Gamma_n\) for each reported dual witness;
- PSD checks through exact principal minors;
- trace normalization;
- every pointwise dual inequality;
- finite-support CD certificates and their residual matrices;
- the half-population certificates for \(n=4,5,6\).

### Certified interval

No interval-only claim is used in the controlling result.

### Floating heuristic

- 272 adversarial mass points for each of \(n=4,5,6\);
- geometric primal minimax estimates;
- worst candidate \(p,G\), active counts, eigenvalue, slack and residual logging.

Every heuristic candidate promoted to the report was independently rationalized
and exactly rechecked.  The mass grid is not called exact and its non-hit is not
used to establish (CD).

## 5. Output interpretation

- `falsifier_summary.json` is an exploratory search ledger, not a theorem.
- `cd_checks.json` contains independently checkable exact finite certificates.
- The exact half-population family is a theorem-level construction because its
  proof is symbolic for every admissible \(2np\in\mathbb Z^3\), not because the
  three sample JSON records happen to pass.
- The basis extractor does not certify a complete mass-simplex atlas: it records
  candidate active patterns only.  Coverage, coefficient signs, boundary
  compatibility and all-cell uniformity remain unproved.

## 6. Controlling test verdict

`PASS FOR THE CLAIMS ACTUALLY MADE.`  The implementation supports the exact
finite witnesses and falsification audit in the K1 record.  It does not support
an all-mass or all-budget upper theorem.
