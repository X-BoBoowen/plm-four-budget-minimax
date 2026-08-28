# PLM-4B P1 C4 line-level and page ledger

Status: final accounting for the bounded P1 revision. Generated-file churn is excluded.

## Source-line accounting

| Relative file | Gross added | Removed | Net | Authorized purpose |
|---|---:|---:|---:|---|
| `main.tex` | 42 | 92 | -50 | C4-02 through C4-08 |
| `appendices/C_q_p_lower.tex` | 11 | 4 | +7 | C4-01 and terminology repair |
| `appendices/D_o_lower.tex` | 2 | 2 | 0 | cite the shared Walsh convention |
| `appendices/E_ab_lower.tex` | 2 | 2 | 0 | cite the shared Walsh convention |
| `appendices/F_m_lower.tex` | 2 | 2 | 0 | cite the shared Walsh convention |
| `CITATION_LOCATION_INDEX.md` | 9 | 3 | +6 | Jin/Gu/TAME locators |
| `MANUSCRIPT_CLAIM_LEDGER.md` | 11 | 8 | +3 | C4 scope and attribution boundaries |
| `PROOF_LOCATION_INDEX.md` | 1 | 1 | 0 | R6 identity only |
| `figures/README.md` | 16 | 0 | +16 | portable C4-09 reproduction instructions |
| **Total** | **96** | **114** | **-18** | line-neutral gate passed |

## Issue-to-page accounting

| Issue | Final location | Page(s) | Accounting result |
|---|---|---:|---|
| C4-01 Walsh closure | Appendix C first convention; D--F cross-references | 21, 23, 25, 27 | +7 net scientific-source lines; no theorem or witness change |
| C4-02 lower-endpoint terminology | abstract, introduction, mechanism/boundary discussion, Appendix C | 1, 6--8, 21 | replaced ambiguous terminology; no domain change |
| C4-03 first-statement quantifiers | abstract and introduction | 1 | compact replacement inside the abstract budget |
| C4-04 budget interpretation | native-interface setup | 2 | four lines of operational explanation |
| C4-05 different-pair assembly | abstract and first lower assembly | 1, 5--6 | one direct statement; later duplicate witness prose removed |
| C4-06 theorem differential | prior-work table and boundary paragraph | 9 | expanded by compressing repeated audit prose |
| C4-07 COLT boundary | prior-work limitations | 9 | one exact included/excluded-field paragraph |
| C4-08 claim-boundary compression | audit table and adjacent prose | 8--9 | principal source of the 50-line main-text reduction |
| C4-09 figure reproduction | reproducibility statement plus `figures/README.md` | 9; source-only README | no page growth |

## Hard page gate

- Unchanged ICLR 2027 style and font/margin files.
- Substantive main text, including Conclusion, ends on page 9.
- References start on page 10; Appendix A follows the references on page 10.
- No negative spacing, font reduction, margin change, or line-compression hack was introduced.
- Final PDF: 32 US-Letter pages; all tables, formulas, and prose remain readable in the 144-dpi full-page render.

