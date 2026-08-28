# Master-R1 / ICLR-2027 Candidate-C0 Equivalence

Audit date: `2026-08-23`.

## Controlling inputs

- Master-R1 `main.tex`: `4AEC180BCB17A32DEB80F27241374D179FF2AD326116C2A81E08F9221208E483`.
- Master-R1 `main.pdf`: `C62942A4ECDC315673C6B37653B814D24627AA3CB71F3D6BBF2ADC59D80ED5A0`.
- Master-R1 `references.bib`: `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37`.

## Complete source comparison

The candidate is a mechanical derivative of Master-R1.  A relative-path and
SHA-256 comparison gives:

| Source family | Files | Result |
|---|---:|---|
| `sections/` | 8 | every file byte-identical |
| `appendices/` | 11 | every file byte-identical |
| `figures/` | 4 | every data, source, and rendered asset byte-identical |
| `tables/` | 2 | every table source byte-identical |
| `macros.tex` | 1 | byte-identical |
| `references.bib` | 1 | byte-identical |

The official `iclr2027_conference.sty`, `iclr2027_conference.bst`,
`fancyhdr.sty`, `natbib.sty`, and `math_commands.tex` in the candidate are
byte-identical to the files freshly downloaded from the official ICLR 2027
template archive.  No ICLR 2026 file was copied.

## Exhaustive `main.tex` diff

There is exactly one added line and no deletion or replacement:

```diff
 \usepackage{hyperref}
+\hypersetup{hidelinks}
 \usepackage{url}
```

Removing that one authorized presentation-only line makes candidate
`main.tex` byte-for-byte equal to Master-R1 `main.tex`.  No path rewrite,
font change, spacing change, margin change, scaling instruction, or
page-limit workaround was introduced.

## Mathematical-object equivalence

Because every theorem-bearing section and appendix file is byte-identical,
the frozen Master-R1 extraction certificates carry over exactly:

| Object | Master-R1 | Candidate-C0 | Frozen extracted-content SHA-256 |
|---|---:|---:|---|
| theorem/lemma/proposition/corollary/definition environments | 14 | 14 | `58BD18A3649C7D9686744EEE9330A182E67E8B6D00BCB39CAFBB56A83782F875` |
| proof environments | 9 | 9 | `557E822FBFA523466696D79F17FF5123AF142A8F75F49941E6716A52D0291DB8` |
| equation/align/gather environments | 97 | 97 | `6C1BEBD2F69EB5061814CF71B4EF74BF3185559F6C708268A7B6D2F7B05D1035` |

Thus all theorem statements, assumptions, quantifiers, proof steps, rates,
estimators, formulas, and hard families are unchanged.

## Required narrative invariants

The title and abstract are unchanged.  The following constraints and
attribution boundaries remain in their original byte-identical locations:

- known public budgets and the M1 measurable-class convention;
- the restriction against arbitrary nonseparable/unencoded class universes;
- no unknown-budget adaptation claim;
- no polynomial-time guarantee for arbitrary black-box representations;
- explicit attribution of the O/R editing architecture to TAME and no claim
  of a new generic editing principle;
- the original claim hierarchy, limitations, conclusion, Figure 1, tables,
  AI-use statement, and reproducibility statement.

## Verdict

`NO SCIENTIFIC DRIFT`.

The only candidate change is the preauthorized hiding of visible hyperlink
frames.  It has no effect on manuscript text, mathematics, pagination, or
clickability.
